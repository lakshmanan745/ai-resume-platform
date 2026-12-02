import fitz  # PyMuPDF
from docx import Document
import io
from typing import Tuple, Dict, Any, Optional
from app.core.security import validate_file_signature
from app.core.config import settings

class DocumentValidationError(Exception):
    def __init__(self, message: str, code: str = "VALIDATION_FAILED"):
        super().__init__(message)
        self.message = message
        self.code = code

def validate_uploaded_document(file_bytes: bytes, filename: str) -> Dict[str, Any]:
    """
    Validates:
    - Magic bytes and extension consistency
    - File size limits
    - Password protection (PDF)
    - Structural integrity (not corrupted)
    - Page count limits
    """
    is_valid_sig, detected_type, error_msg = validate_file_signature(file_bytes, filename)
    if not is_valid_sig:
        raise DocumentValidationError(error_msg, code="INVALID_SIGNATURE")
    
    file_size = len(file_bytes)
    page_count = 1
    is_scanned = False
    
    if detected_type == "pdf":
        try:
            doc = fitz.open(stream=file_bytes, filetype="pdf")
            if doc.is_encrypted:
                raise DocumentValidationError(
                    "Password-protected PDF files cannot be analyzed. Please remove the password and re-upload.",
                    code="PASSWORD_PROTECTED"
                )
            page_count = len(doc)
            if page_count == 0:
                raise DocumentValidationError("PDF document has 0 pages.", code="EMPTY_DOCUMENT")
            if page_count > settings.MAX_PAGE_COUNT:
                raise DocumentValidationError(
                    f"Document has {page_count} pages, exceeding the maximum limit of {settings.MAX_PAGE_COUNT} pages.",
                    code="PAGE_LIMIT_EXCEEDED"
                )
            
            # Check if scanned (sample text from pages)
            total_text_length = 0
            for page in doc:
                total_text_length += len(page.get_text().strip())
                
            if total_text_length < 30:
                is_scanned = True
                
            doc.close()
        except fitz.FileDataError as e:
            raise DocumentValidationError(f"Corrupted or invalid PDF file: {str(e)}", code="CORRUPTED_PDF")
        except DocumentValidationError:
            raise
        except Exception as e:
            raise DocumentValidationError(f"Error inspecting PDF document: {str(e)}", code="PDF_INSPECTION_ERROR")
            
    elif detected_type == "docx":
        try:
            doc_stream = io.BytesIO(file_bytes)
            docx_doc = Document(doc_stream)
            # Rough page count estimate for DOCX based on paragraph count & word count
            word_count = sum(len(p.text.split()) for p in docx_doc.paragraphs)
            page_count = max(1, (word_count // 350) + 1)
            
            if word_count < 10 and len(docx_doc.tables) == 0:
                raise DocumentValidationError("DOCX file contains virtually no readable text.", code="EMPTY_DOCUMENT")
        except DocumentValidationError:
            raise
        except Exception as e:
            raise DocumentValidationError(f"Corrupted or invalid DOCX document: {str(e)}", code="CORRUPTED_DOCX")

    return {
        "file_type": detected_type,
        "file_size_bytes": file_size,
        "page_count": page_count,
        "is_scanned": is_scanned,
        "is_valid": True
    }
