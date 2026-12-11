import os
import uuid
import logging
from typing import Dict, Any, List, Tuple
import pymupdf as fitz

logger = logging.getLogger(__name__)


class PDFProcessingError(Exception):
    pass


class PDFService:
    @staticmethod
    def validate_pdf(file_path: str) -> None:
        """Validate if the file exists and is a valid non-empty PDF."""
        if not os.path.exists(file_path):
            raise PDFProcessingError("Uploaded file does not exist on disk.")
        
        file_size = os.path.getsize(file_path)
        if file_size == 0:
            raise PDFProcessingError("The uploaded PDF file is empty (0 bytes).")
        
        # Check PDF header bytes
        with open(file_path, "rb") as f:
            header = f.read(5)
            if not header.startswith(b"%PDF-"):
                raise PDFProcessingError("The uploaded file does not have a valid PDF header.")

    @staticmethod
    def extract_document_info(file_path: str, uploads_dir: str) -> Dict[str, Any]:
        """
        Open the PDF using PyMuPDF, extract metadata, page count, text,
        and render a cover thumbnail if possible.
        """
        PDFService.validate_pdf(file_path)
        
        try:
            doc = fitz.open(file_path)
        except Exception as e:
            raise PDFProcessingError(f"Corrupted or invalid PDF format: {str(e)}")

        if doc.is_encrypted:
            raise PDFProcessingError("This PDF is password-protected or encrypted. Please provide an unencrypted PDF.")

        total_pages = len(doc)
        if total_pages == 0:
            doc.close()
            raise PDFProcessingError("The PDF contains no pages.")

        # Extract metadata
        meta = doc.metadata or {}
        raw_title = (meta.get("title") or "").strip()
        raw_author = (meta.get("author") or "").strip()

        # Render first page as cover thumbnail if possible
        cover_filename = None
        try:
            covers_dir = os.path.join(uploads_dir, "covers")
            os.makedirs(covers_dir, exist_ok=True)
            first_page = doc.load_page(0)
            pix = first_page.get_pixmap(dpi=150)
            cover_filename = f"cover_{uuid.uuid4().hex}.png"
            cover_path = os.path.join(covers_dir, cover_filename)
            pix.save(cover_path)
        except Exception as e:
            logger.warning(f"Could not generate cover thumbnail: {e}")
            cover_filename = None

        # Extract text page-by-page and chunk it
        pages_text: List[Tuple[int, str]] = []
        total_text_length = 0

        for page_num in range(total_pages):
            try:
                page = doc.load_page(page_num)
                text = page.get_text("text").strip()
                if text:
                    pages_text.append((page_num + 1, text))
                    total_text_length += len(text)
            except Exception as e:
                logger.warning(f"Failed to extract text from page {page_num + 1}: {e}")

        doc.close()

        has_extractable_text = total_text_length > 50

        # Create structured chunks for retrieval and summarization
        chunks = PDFService._create_chunks(pages_text)

        return {
            "total_pages": total_pages,
            "title": raw_title if raw_title else None,
            "author": raw_author if raw_author else "Unknown Author",
            "cover_image_filename": cover_filename,
            "has_extractable_text": has_extractable_text,
            "extracted_pages": pages_text,
            "chunks": chunks
        }

    @staticmethod
    def _create_chunks(pages_text: List[Tuple[int, str]], chunk_word_size: int = 500) -> List[Dict[str, Any]]:
        """Split page texts into manageable overlapping semantic chunks."""
        chunks: List[Dict[str, Any]] = []
        chunk_idx = 0

        for page_num, text in pages_text:
            words = text.split()
            if not words:
                continue

            for i in range(0, len(words), chunk_word_size):
                chunk_words = words[i:i + chunk_word_size]
                chunk_text = " ".join(chunk_words)
                chunks.append({
                    "chunk_index": chunk_idx,
                    "page_number": page_num,
                    "content": chunk_text,
                    "token_count": len(chunk_words)
                })
                chunk_idx += 1

        return chunks
