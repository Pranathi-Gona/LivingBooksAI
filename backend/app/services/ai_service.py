import os
import re
import math
import json
import logging
from typing import List, Dict, Any, Optional
from collections import Counter

from app.core.config import settings

logger = logging.getLogger(__name__)

STOP_WORDS = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and", "any", "are",
    "aren't", "as", "at", "be", "because", "been", "before", "being", "below", "between", "both",
    "but", "by", "can't", "cannot", "could", "couldn't", "did", "didn't", "do", "does", "doesn't",
    "doing", "don't", "down", "during", "each", "few", "for", "from", "further", "had", "hadn't",
    "has", "hasn't", "have", "haven't", "having", "he", "he'd", "he'll", "he's", "her", "here",
    "here's", "hers", "herself", "him", "himself", "his", "how", "how's", "i", "i'd", "i'll",
    "i'm", "i've", "if", "in", "into", "is", "isn't", "it", "it's", "its", "itself", "let's",
    "me", "more", "most", "mustn't", "my", "myself", "no", "nor", "not", "of", "off", "on",
    "once", "only", "or", "other", "ought", "our", "ours", "ourselves", "out", "over", "own",
    "same", "shan't", "she", "she'd", "she'll", "she's", "should", "shouldn't", "so", "some",
    "such", "than", "that", "that's", "the", "their", "theirs", "them", "themselves", "then",
    "there", "there's", "these", "they", "they'd", "they'll", "they're", "they've", "this",
    "those", "through", "to", "too", "under", "until", "up", "very", "was", "wasn't", "we",
    "we'd", "we'll", "we're", "we've", "were", "weren't", "what", "what's", "when", "when's",
    "where", "where's", "which", "while", "who", "who's", "whom", "why", "why's", "with",
    "won't", "would", "wouldn't", "you", "you'd", "you'll", "you're", "you've", "your", "yours"
}


def tokenize(text: str) -> List[str]:
    """Tokenize and filter stop words."""
    words = re.findall(r'\b[a-zA-Z]{2,}\b', text.lower())
    return [w for w in words if w not in STOP_WORDS]


class AIService:
    @classmethod
    def is_ai_configured(cls) -> bool:
        """Check if an active AI provider API key is configured."""
        return bool(settings.GEMINI_API_KEY or settings.OPENAI_API_KEY)

    @classmethod
    def get_ai_status(cls) -> Dict[str, Any]:
        """Return the current AI provider configuration status."""
        configured = cls.is_ai_configured()
        provider = "gemini" if settings.GEMINI_API_KEY else ("openai" if settings.OPENAI_API_KEY else "none")
        return {
            "configured": configured,
            "provider": provider,
            "model": settings.AI_MODEL,
            "message": "AI service active" if configured else "AI API key not configured. Offline extraction mode is active."
        }

    @classmethod
    def _call_gemini(cls, prompt: str, system_instruction: Optional[str] = None) -> Optional[str]:
        """Invoke Google Gemini API using google-generativeai."""
        if not settings.GEMINI_API_KEY:
            return None
        
        try:
            import google.generativeai as genai
            genai.configure(api_key=settings.GEMINI_API_KEY)
            
            model_name = settings.AI_MODEL or "gemini-1.5-flash"
            model = genai.GenerativeModel(
                model_name=model_name,
                system_instruction=system_instruction
            )
            response = model.generate_content(prompt)
            if response and response.text:
                return response.text.strip()
        except Exception as e:
            logger.error(f"Gemini API generation error: {e}")
            raise e
        return None

    @classmethod
    def generate_text(cls, prompt: str, system_instruction: Optional[str] = None) -> Optional[str]:
        """Dispatch text generation to configured LLM provider."""
        if settings.GEMINI_API_KEY:
            return cls._call_gemini(prompt, system_instruction)
        return None

    # ---------------------------------------------------------
    # Retrieval-Augmented Passage Matching (TF-IDF & Cosine Similarity)
    # ---------------------------------------------------------
    @classmethod
    def retrieve_relevant_chunks(
        cls,
        query: str,
        chunks: List[Dict[str, Any]],
        top_k: int = 4
    ) -> List[Dict[str, Any]]:
        """
        Retrieve top_k most semantically relevant chunks for a query
        using TF-IDF cosine similarity.
        """
        if not chunks:
            return []

        query_tokens = tokenize(query)
        if not query_tokens:
            query_tokens = query.lower().split()

        # Build corpus DF
        num_docs = len(chunks)
        doc_tokens = [tokenize(c["content"]) for c in chunks]
        df = Counter()
        for tokens in doc_tokens:
            unique_terms = set(tokens)
            for t in unique_terms:
                df[t] += 1

        # Query vector: tf * idf
        query_tf = Counter(query_tokens)
        query_vec = {}
        for term, count in query_tf.items():
            idf = math.log((1 + num_docs) / (1 + df.get(term, 0))) + 1.0
            query_vec[term] = count * idf

        q_norm = math.sqrt(sum(v * v for v in query_vec.values())) or 1.0

        scored = []
        for idx, tokens in enumerate(doc_tokens):
            if not tokens:
                continue
            doc_tf = Counter(tokens)
            doc_len = len(tokens)
            doc_vec = {}
            for term, count in doc_tf.items():
                idf = math.log((1 + num_docs) / (1 + df[term])) + 1.0
                doc_vec[term] = (count / doc_len) * idf

            # Dot product
            dot = sum(query_vec[t] * doc_vec[t] for t in query_vec if t in doc_vec)
            d_norm = math.sqrt(sum(v * v for v in doc_vec.values())) or 1.0
            similarity = dot / (q_norm * d_norm)

            if similarity > 0.02:
                scored.append({
                    **chunks[idx],
                    "score": similarity
                })

        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:top_k]

    # ---------------------------------------------------------
    # Extractive Fallback Summarizer (Offline mode)
    # ---------------------------------------------------------
    @classmethod
    def extractive_summary(cls, text: str, max_sentences: int = 6) -> str:
        """Extract top representative sentences using frequency weighting."""
        raw_sentences = re.split(r'(?<=[.!?])\s+', text)
        sentences = [s.strip() for s in raw_sentences if len(s.strip()) > 25]
        if not sentences:
            return text[:500] + "..." if len(text) > 500 else text

        if len(sentences) <= max_sentences:
            return "\n\n".join(sentences)

        # Calculate word frequencies
        words = tokenize(text)
        if not words:
            return "\n\n".join(sentences[:max_sentences])

        word_freq = Counter(words)
        max_freq = max(word_freq.values()) or 1
        for w in word_freq:
            word_freq[w] /= max_freq

        # Score sentences
        scored_sentences = []
        for i, s in enumerate(sentences):
            s_words = tokenize(s)
            score = sum(word_freq.get(w, 0) for w in s_words) / max(1, len(s_words))
            scored_sentences.append((score, i, s))

        # Pick top sentences
        scored_sentences.sort(key=lambda x: x[0], reverse=True)
        selected = scored_sentences[:max_sentences]
        # Sort back to chronological reading order
        selected.sort(key=lambda x: x[1])

        return "\n\n".join(item[2] for item in selected)
