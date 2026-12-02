import pytest
import fitz
from app.document_processing.validator import validate_uploaded_document, DocumentValidationError
from app.document_processing.classifier import classify_document_layout
from app.document_processing.pdf_processor import PDFLayoutProcessor
from app.document_processing.docx_processor import DOCXProcessor

def test_valid_pdf_validation(sample_pdf_bytes):
    result = validate_uploaded_document(sample_pdf_bytes, "resume.pdf")
    assert result["is_valid"] is True
    assert result["file_type"] == "pdf"
    assert result["page_count"] == 1
    assert result["is_scanned"] is False

def test_valid_docx_validation(sample_docx_bytes):
    result = validate_uploaded_document(sample_docx_bytes, "resume.docx")
    assert result["is_valid"] is True
    assert result["file_type"] == "docx"
    assert result["page_count"] >= 1

def test_empty_document_rejection():
    with pytest.raises(DocumentValidationError) as exc_info:
        validate_uploaded_document(b"", "empty.pdf")
    assert "corrupted" in str(exc_info.value).lower()

def test_corrupted_pdf_rejection():
    fake_pdf = b"%PDF-1.4\nCorrupted binary junk that cannot be opened as a real PDF %%EOF"
    with pytest.raises(DocumentValidationError):
        validate_uploaded_document(fake_pdf, "corrupted.pdf")

def test_mismatched_extension_rejection(sample_pdf_bytes):
    # PDF magic bytes passed with .docx extension
    with pytest.raises(DocumentValidationError) as exc_info:
        validate_uploaded_document(sample_pdf_bytes, "fake_doc.docx")
    assert "extension" in str(exc_info.value).lower()

def test_password_protected_pdf():
    # Create password-encrypted PDF
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((50, 50), "Secret text")
    # Encrypt with owner/user password
    enc_bytes = doc.tobytes(encryption=fitz.PDF_ENCRYPT_AES_256, user_pw="secret123", owner_pw="secret123")
    doc.close()
    
    with pytest.raises(DocumentValidationError) as exc_info:
        validate_uploaded_document(enc_bytes, "protected.pdf")
    assert "password" in str(exc_info.value).lower()

def test_pdf_layout_processor_text_extraction(sample_pdf_bytes):
    proc = PDFLayoutProcessor(sample_pdf_bytes)
    text = proc.extract_full_text()
    assert "Jane Doe" in text
    assert "FastAPI" in text
    assert "React" in text
    proc.close()

def test_docx_processor_text_extraction(sample_docx_bytes):
    proc = DOCXProcessor(sample_docx_bytes)
    text = proc.extract_full_text()
    assert "John Smith" in text
    assert "CloudScale" in text
    assert "PostgreSQL" in text
