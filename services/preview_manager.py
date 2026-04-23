import os
import fitz  # PyMuPDF
import docx
import pandas as pd
from PIL import Image, ImageTk
from core.logger import logger

class PreviewManager:
    _document_cache = {} # path -> doc

    @classmethod
    def _get_pdf_doc(cls, file_path):
        """Helper to get or open a PDF document."""
        if file_path not in cls._document_cache:
            # Close other docs if cache gets too big (optional, for simplicity we keep it simple)
            if len(cls._document_cache) > 5:
                oldest = next(iter(cls._document_cache))
                cls._document_cache[oldest].close()
                del cls._document_cache[oldest]
            
            try:
                cls._document_cache[file_path] = fitz.open(file_path)
            except Exception as e:
                logger.error(f"Failed to open PDF {file_path}: {e}")
                return None
        return cls._document_cache[file_path]

    @classmethod
    def clear_cache(cls):
        """Closes all open documents."""
        for doc in cls._document_cache.values():
            doc.close()
        cls._document_cache.clear()

    @staticmethod
    def get_image_preview(file_path, max_size=(800, 800)):
        """Returns a PhotoImage for an image file."""
        try:
            img = Image.open(file_path)
            img.thumbnail(max_size)
            return ImageTk.PhotoImage(img)
        except Exception as e:
            logger.error(f"Error generating image preview for {file_path}: {e}")
            return None

    @classmethod
    def get_pdf_preview(cls, file_path, page_num=0, zoom=1.0):
        """Returns a PhotoImage of a PDF page with specified zoom."""
        try:
            doc = cls._get_pdf_doc(file_path)
            if not doc: return None
            
            page = doc.load_page(page_num)
            # Use high DPI for better quality
            mat = fitz.Matrix(zoom * 2, zoom * 2) # Multiply by 2 for higher resolution
            pix = page.get_pixmap(matrix=mat)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            return ImageTk.PhotoImage(img)
        except Exception as e:
            logger.error(f"Error generating PDF preview for {file_path}: {e}")
            return None

    @staticmethod
    def get_word_text(file_path):
        """Returns the text content of a Word document."""
        try:
            doc = docx.Document(file_path)
            full_text = []
            for para in doc.paragraphs:
                full_text.append(para.text)
            return "\n".join(full_text)
        except Exception as e:
            logger.error(f"Error reading Word file {file_path}: {e}")
            return "Could not read Word file."

    @staticmethod
    def get_excel_data(file_path):
        """Returns a DataFrame or list of dicts from an Excel file."""
        try:
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path, nrows=50) # Preview first 50 rows
            else:
                df = pd.read_excel(file_path, nrows=50)
            return df
        except Exception as e:
            logger.error(f"Error reading Excel file {file_path}: {e}")
            return None

    @classmethod
    def get_pdf_info(cls, file_path):
        """Returns total pages and other info from a PDF."""
        try:
            doc = cls._get_pdf_doc(file_path)
            if not doc: return {"total_pages": 0}
            return {"total_pages": doc.page_count}
        except Exception as e:
            logger.error(f"Error getting PDF info for {file_path}: {e}")
            return {"total_pages": 0}

    @staticmethod
    def get_text_content(file_path):
        """Returns content of a text-based file."""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read(5000) # Read first 5000 chars
        except Exception as e:
            logger.error(f"Error reading text file {file_path}: {e}")
            return "Could not read file."
