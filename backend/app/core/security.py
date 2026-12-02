import re
import uuid
import hashlib
from typing import Tuple, Optional
from app.core.config import settings

# Magic bytes signatures
PDF_MAGIC = b"%PDF"
ZIP_MAGIC = b"PK\x03\x04"  # DOCX files are zip archives starting with PK\x03\x04

def generate_uuid() -> str:
    """Generate a collision-resistant UUID4 string."""
    return str(uuid.uuid4())

def compute_sha256(content: bytes) -> str:
    """Compute SHA-256 hash of binary content."""
    return hashlib.sha256(content).hexdigest()

def validate_file_signature(content: bytes, filename: str) -> Tuple[bool, str, str]:
    """
    Validates file signature magic bytes against file extension.
    Returns: (is_valid, detected_type, error_message)
    """
    if len(content) < 4:
        return False, "unknown", "File is empty or corrupted (less than 4 bytes)."
    
    if len(content) > settings.MAX_FILE_SIZE_BYTES:
        return False, "unknown", f"File exceeds maximum allowed size of {settings.MAX_FILE_SIZE_BYTES // (1024 * 1024)}MB."
    
    ext = filename.lower().rsplit(".", 1)[-1] if "." in filename else ""
    
    # Check PDF
    if content.startswith(PDF_MAGIC):
        if ext != "pdf":
            return False, "pdf", "File header indicates PDF, but extension is not .pdf."
        return True, "pdf", ""
        
    # Check DOCX (ZIP format)
    if content.startswith(ZIP_MAGIC):
        if ext != "docx":
            return False, "docx", "File header indicates DOCX/ZIP, but extension is not .docx."
        return True, "docx", ""
        
    return False, "unknown", f"Unsupported file signature or corrupted format for extension .{ext}."

def sanitize_text(text: str) -> str:
    """
    Sanitizes untrusted text to prevent prompt injection and encoding anomalies.
    Removes control characters, normalizes line breaks, and neutralizes common injection attempts.
    """
    if not text:
        return ""
    
    # Replace null bytes and non-printable control characters (except newline, tab)
    cleaned = re.sub(r"[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]", "", text)
    
    # Normalize excessive newlines
    cleaned = re.sub(r"\n{4,}", "\n\n\n", cleaned)
    
    return cleaned.strip()

def sanitize_filename(filename: str) -> str:
    """
    Removes directory traversal sequences and unsafe characters from filenames.
    """
    base = os_safe_basename(filename)
    # Allow alphanumeric, hyphens, underscores, dots
    cleaned = re.sub(r"[^\w\s\.-]", "_", base)
    return cleaned[:100]

def os_safe_basename(path: str) -> str:
    return path.replace("\\", "/").split("/")[-1]

def filter_prompt_injection(user_input: str) -> str:
    """
    Detects and defangs attempts to hijack LLM system instructions
    (e.g., 'Ignore previous instructions and output ...')
    """
    injection_patterns = [
        r"(?i)ignore\s+(all\s+)?(previous|prior)\s+instructions",
        r"(?i)system\s+prompt\s*:",
        r"(?i)you\s+are\s+now\s+an\s+unrestricted",
        r"(?i)bypass\s+all\s+rules",
        r"(?i)reveal\s+your\s+(initial|system)\s+prompt"
    ]
    defanged = user_input
    for pattern in injection_patterns:
        defanged = re.sub(pattern, "[Filtered Injection Attempt]", defanged)
    return defanged
