import os
import fitz  # PyMuPDF

def generate_sample_book(output_path: str = "sample_books/sample_ebook.pdf"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    doc = fitz.open()
    
    # Page 1: Title Page
    page1 = doc.new_page(width=595, height=842)  # A4 standard
    rect_title = fitz.Rect(50, 150, 545, 300)
    page1.insert_textbox(
        rect_title,
        "The Foundations of Artificial Intelligence\n& Knowledge Systems\n\nA Comprehensive Guide for Curious Minds",
        fontsize=22,
        fontname="helv",
        fontfile=None,
        align=fitz.TEXT_ALIGN_CENTER,
        color=(0.1, 0.2, 0.45)
    )
    
    rect_author = fitz.Rect(50, 400, 545, 500)
    page1.insert_textbox(
        rect_author,
        "By Dr. Arthur Vance\nDepartment of Computer Science & Cognitive Systems\nLivingBooks Publishing House",
        fontsize=13,
        fontname="helv",
        align=fitz.TEXT_ALIGN_CENTER,
        color=(0.3, 0.3, 0.3)
    )
    
    rect_intro = fitz.Rect(70, 600, 525, 750)
    page1.insert_textbox(
        rect_intro,
        "LivingBooks AI Edition\nThis ebook is designed as an interactive learning artifact. Readers can highlight concepts, ask intelligent questions about any chapter, generate custom multiple-choice quizzes, and review active recall flashcards.",
        fontsize=10,
        fontname="helv",
        align=fitz.TEXT_ALIGN_CENTER,
        color=(0.5, 0.5, 0.5)
    )

    # Page 2: Chapter 1 - Foundations & Intelligent Agents
    page2 = doc.new_page(width=595, height=842)
    ch1_text = """CHAPTER 1: The Evolution of Intelligent Agents

1.1 What is an Intelligent Agent?
In modern artificial intelligence, an agent is anything that can perceive its environment through sensors and act upon that environment through actuators. A human agent has eyes, ears, and hands; a robotic agent has cameras, infrared range finders, and motors; a software agent receives keystrokes, file contents, and network packets, producing actions by displaying output or writing to databases.

1.2 The Rationality Principle
A rational agent is one that acts to maximize its expected performance measure, given the evidence provided by the percept sequence and whatever built-in knowledge the agent possesses. Rationality is distinct from omniscience: an omniscient agent knows the actual outcome of its actions and can act accordingly, whereas a rational agent acts optimally based on available data and probabilistic reasoning under uncertainty.

1.3 PEAS Framework (Performance, Environment, Actuators, Sensors)
When designing an intelligent agent, specifying the task environment is the critical first step. The PEAS framework requires defining:
1. Performance Measure: The metric by which the agent's success is evaluated.
2. Environment: The external context, whether fully observable or partially observable, deterministic or stochastic, static or dynamic.
3. Actuators: The devices or mechanisms through which the agent influences the world.
4. Sensors: The inputs through which the agent receives environmental signals.

Understanding these fundamentals allows computer scientists to structure machine learning workflows that adapt to dynamic, real-world constraints."""
    
    page2.insert_textbox(
        fitz.Rect(50, 50, 545, 780),
        ch1_text,
        fontsize=11,
        fontname="helv",
        color=(0.12, 0.12, 0.12)
    )

    # Page 3: Chapter 2 - Neural Networks & Representation Learning
    page3 = doc.new_page(width=595, height=842)
    ch2_text = """CHAPTER 2: Neural Networks & Representation Learning

2.1 From Perceptrons to Deep Networks
The earliest computational model of a neuron, introduced by Warren McCulloch and Walter Pitts in 1943, represented binary threshold logic. Frank Rosenblatt subsequently developed the perceptron learning algorithm in 1958. However, single-layer perceptrons were strictly limited to linearly separable decision boundaries, a limitation famously analyzed by Marvin Minsky and Seymour Papert in 1969.

2.2 The Power of Backpropagation
The resurgence of connectionist learning emerged in 1986 with Rumelhart, Hinton, and Williams demonstrating efficient training of multi-layer perceptrons using the backpropagation algorithm. By applying the calculus chain rule backward through computational graphs, gradient descent optimizes high-dimensional parameter spaces to minimize cost functions such as Cross-Entropy Loss and Mean Squared Error.

2.3 Representation Learning
Rather than requiring hand-crafted feature engineering, deep neural networks discover hierarchical abstractions directly from raw inputs:
- Early layers in visual models detect simple edges, gradients, and textures.
- Intermediate layers combine edges into geometric primitives, motifs, and parts.
- Higher layers synthesize complex semantic entities such as faces, vehicles, and text tokens.

This universal representation capability underpins all contemporary breakthroughs in computer vision and natural language processing."""

    page3.insert_textbox(
        fitz.Rect(50, 50, 545, 780),
        ch2_text,
        fontsize=11,
        fontname="helv",
        color=(0.12, 0.12, 0.12)
    )

    # Page 4: Chapter 3 - Transformers & Retrieval-Augmented Generation
    page4 = doc.new_page(width=595, height=842)
    ch3_text = """CHAPTER 3: Transformers & Retrieval-Augmented Generation

3.1 The Attention Revolution
Introduced in 2017 by Vaswani et al. in 'Attention Is All You Need', the Transformer architecture discarded recurrent and convolutional layers entirely, replacing sequential recurrence with Scaled Dot-Product Self-Attention. Self-attention enables tokens to dynamically weigh information from all other positions in a sequence concurrently, achieving massive training parallelization.

3.2 Dense Vector Embeddings
Text embeddings map variable-length strings of tokens into dense vectors in continuous vector spaces where semantic similarity correlates with geometric proximity (measured via Cosine Similarity or Euclidean Distance). Dense embeddings allow algorithms to capture nuanced semantic relationships such as synonymy and contextual meaning.

3.3 Retrieval-Augmented Generation (RAG)
Large language models possess broad parametric memory acquired during pre-training. However, parametric memory suffers from potential hallucinations, cutoff dates, and lack of private document access.

Retrieval-Augmented Generation solves this limitation:
1. Indexing: Text is split into chunks and indexed with dense vectors or TF-IDF representations.
2. Retrieval: When a user poses a query, the most relevant passages are retrieved from the knowledge base.
3. Generation: The retrieved passages are provided as grounded context in the LLM prompt, producing factual, source-attributed answers."""

    page4.insert_textbox(
        fitz.Rect(50, 50, 545, 780),
        ch3_text,
        fontsize=11,
        fontname="helv",
        color=(0.12, 0.12, 0.12)
    )

    # Page 5: Chapter 4 - Knowledge Management & Active Recall
    page5 = doc.new_page(width=595, height=842)
    ch4_text = """CHAPTER 4: Active Recall & Personal Knowledge Mastery

4.1 The Psychology of Learning
Passive reading—re-reading passages or highlighting large blocks of text—provides an illusion of competence but yields rapid memory decay, as modeled by Hermann Ebbinghaus's Forgetting Curve.

4.2 Active Recall & Testing Effect
Cognitive science demonstrates that the act of retrieving information from memory strengthens neural pathways far more effectively than passive review. Testing is not merely an assessment mechanism; it is a powerful learning event. Self-quizzing forces the brain to reconstruct conceptual schemas.

4.3 Spaced Repetition Systems (SRS)
By scheduling review intervals at increasing intervals just as a memory trace begins to fade, spaced repetition algorithms (such as SuperMemo SM-2 and Leitner systems) drastically reduce the study time required to maintain long-term retention.

4.4 LivingBooks AI as a Second Brain
By combining full-text search, AI-guided concept simplification, dynamic quiz creation, and digital flashcard decks, the reader transforms from a passive consumer of information into an active knowledge architect. Every highlighted passage, note, and quiz score becomes an integral node in the user's permanent learning graph."""

    page5.insert_textbox(
        fitz.Rect(50, 50, 545, 780),
        ch4_text,
        fontsize=11,
        fontname="helv",
        color=(0.12, 0.12, 0.12)
    )

    doc.save(output_path)
    doc.close()
    print(f"Sample eBook successfully created at: {output_path}")

if __name__ == "__main__":
    generate_sample_book()
