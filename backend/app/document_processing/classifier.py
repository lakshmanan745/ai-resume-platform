import fitz
from docx import Document
import io
from typing import Dict, Any, List

def classify_document_layout(file_bytes: bytes, file_type: str) -> Dict[str, Any]:
    """
    Classifies resume layout:
    - Text-based vs scanned
    - Single-column vs multi-column
    - Presence of tables, visual divider lines, headers/footers
    - Typography metrics (primary font family, heading sizes, body size)
    """
    if file_type == "pdf":
        return _classify_pdf(file_bytes)
    elif file_type == "docx":
        return _classify_docx(file_bytes)
    else:
        return {
            "format": file_type,
            "column_layout": "single_column",
            "is_scanned": False,
            "has_tables": False,
            "estimated_template_complexity": "low"
        }

def _classify_pdf(file_bytes: bytes) -> Dict[str, Any]:
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    page_count = len(doc)
    
    total_blocks = 0
    left_positions = []
    font_sizes = []
    font_names = set()
    has_vector_lines = False
    
    for page in doc:
        # Check drawings (horizontal lines, header backgrounds)
        drawings = page.get_drawings()
        if len(drawings) > 0:
            has_vector_lines = True
            
        page_dict = page.get_text("dict")
        blocks = page_dict.get("blocks", [])
        for block in blocks:
            if block.get("type") == 0:  # text block
                total_blocks += 1
                bbox = block.get("bbox", (0, 0, 0, 0))
                left_positions.append(bbox[0])
                for line in block.get("lines", []):
                    for span in line.get("spans", []):
                        font_sizes.append(span.get("size", 10.0))
                        font_names.add(span.get("font", "Unknown"))
                        
    doc.close()
    
    # Analyze column distribution
    # If substantial text starts across distinct horizontal partitions (e.g. x < 200 and x > 300)
    is_multi_column = False
    if left_positions:
        left_col_count = sum(1 for x in left_positions if x < 240)
        right_col_count = sum(1 for x in left_positions if x >= 240)
        total = len(left_positions)
        if total >= 6 and (left_col_count / total > 0.25) and (right_col_count / total > 0.25):
            is_multi_column = True
            
    avg_body_font_size = 10.5
    if font_sizes:
        # Most frequent font size is usually body text
        from collections import Counter
        most_common_size = Counter([round(s, 1) for s in font_sizes]).most_common(1)[0][0]
        avg_body_font_size = most_common_size
        
    return {
        "format": "pdf",
        "page_count": page_count,
        "is_scanned": total_blocks < 3,
        "column_layout": "multi_column" if is_multi_column else "single_column",
        "has_vector_lines": has_vector_lines,
        "primary_fonts": list(font_names)[:5],
        "estimated_body_font_size": avg_body_font_size,
        "estimated_template_complexity": "medium" if is_multi_column or has_vector_lines else "low"
    }

def _classify_docx(file_bytes: bytes) -> Dict[str, Any]:
    doc = Document(io.BytesIO(file_bytes))
    has_tables = len(doc.tables) > 0
    table_columns = 0
    if has_tables:
        table_columns = max(len(t.columns) for t in doc.tables)
        
    # Check section columns
    is_multi_column = False
    for section in doc.sections:
        # OOXML section column check or multi-column table layout
        if has_tables and table_columns >= 2:
            is_multi_column = True
            
    fonts = set()
    for p in doc.paragraphs[:20]:
        for r in p.runs:
            if r.font.name:
                fonts.add(r.font.name)
                
    return {
        "format": "docx",
        "page_count": max(1, (len(doc.paragraphs) // 15) + 1),
        "is_scanned": False,
        "column_layout": "multi_column" if is_multi_column else "single_column",
        "has_tables": has_tables,
        "table_count": len(doc.tables),
        "primary_fonts": list(fonts) if fonts else ["Calibri"],
        "estimated_template_complexity": "medium" if has_tables else "low"
    }
