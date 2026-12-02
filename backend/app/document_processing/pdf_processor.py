import fitz
import os
import io
import re
from typing import Dict, Any, List, Tuple, Optional

class PDFLayoutProcessor:
    def __init__(self, file_bytes: bytes):
        self.doc = fitz.open(stream=file_bytes, filetype="pdf")
        
    def close(self):
        if self.doc:
            self.doc.close()

    def get_page_count(self) -> int:
        return len(self.doc)

    def extract_full_text(self) -> str:
        """Extracts text in natural reading order."""
        full_text = []
        for page_idx in range(len(self.doc)):
            page = self.doc[page_idx]
            # Use sort=True for natural reading flow
            text = page.get_text("text", sort=True)
            if text:
                full_text.append(text.strip())
        return "\n\n".join(full_text)

    def extract_layout_map(self) -> Dict[str, Any]:
        """
        Builds a comprehensive layout map capturing:
        - Page dimensions (width, height)
        - Section headings and their coordinates
        - Paragraph bounding boxes
        - Font styles, sizes, and colors
        """
        pages_layout = []
        
        for page_idx, page in enumerate(self.doc):
            rect = page.rect
            page_dict = page.get_text("dict")
            blocks = []
            
            for b in page_dict.get("blocks", []):
                if b.get("type") == 0:  # Text block
                    lines = []
                    block_text_parts = []
                    for line in b.get("lines", []):
                        line_spans = []
                        for span in line.get("spans", []):
                            span_text = span.get("text", "")
                            if span_text:
                                block_text_parts.append(span_text)
                                line_spans.append({
                                    "text": span_text,
                                    "font": span.get("font", "Helvetica"),
                                    "size": round(span.get("size", 10.0), 1),
                                    "flags": span.get("flags", 0),  # 2 = italic, 16 = bold
                                    "color": span.get("color", 0),
                                    "bbox": list(span.get("bbox", []))
                                })
                        lines.append(line_spans)
                    
                    full_block_text = " ".join("".join(s["text"] for s in l) for l in lines).strip()
                    if full_block_text:
                        blocks.append({
                            "bbox": list(b.get("bbox", [])),
                            "text": full_block_text,
                            "lines": lines
                        })
                        
            pages_layout.append({
                "page_number": page_idx + 1,
                "width": rect.width,
                "height": rect.height,
                "blocks": blocks
            })
            
        return {
            "total_pages": len(self.doc),
            "pages": pages_layout
        }

    def render_page_to_png(self, page_number: int = 1, dpi: int = 150) -> bytes:
        """Renders a PDF page to PNG image bytes for visual inspection."""
        if page_number < 1 or page_number > len(self.doc):
            page_number = 1
        page = self.doc[page_number - 1]
        pix = page.get_pixmap(dpi=dpi)
        return pix.tobytes("png")

    def replace_section_content_in_place(
        self,
        section_heading: str,
        new_content_paragraphs: List[str]
    ) -> Tuple[bytes, bool, str]:
        """
        Attempts targeted region redaction & text insertion for a specific section.
        Preserves original headers, background graphics, margins, and unaffected sections.
        Returns: (modified_pdf_bytes, success, message)
        """
        heading_pattern = re.compile(re.escape(section_heading), re.IGNORECASE)
        target_page_idx = -1
        heading_bbox = None
        next_heading_bbox = None
        
        # Scan pages to find section heading block
        for page_idx, page in enumerate(self.doc):
            text_instances = page.search_for(section_heading)
            if text_instances:
                target_page_idx = page_idx
                heading_bbox = text_instances[0]
                break
                
        if target_page_idx == -1 or not heading_bbox:
            return self.doc.tobytes(), False, f"Section '{section_heading}' not found in document coordinates."
            
        page = self.doc[target_page_idx]
        page_dict = page.get_text("dict")
        blocks = page_dict.get("blocks", [])
        
        # Identify text blocks directly below this heading up to the next heading or page bottom
        y_start = heading_bbox.y1 + 4
        y_end = page.rect.height - 36  # Default bottom margin
        
        # Find next major heading below
        for b in blocks:
            if b.get("type") == 0:
                bbox = fitz.Rect(b["bbox"])
                if bbox.y0 > y_start + 10:
                    # Check if this block looks like another section heading
                    for line in b.get("lines", []):
                        for span in line.get("spans", []):
                            txt = span.get("text", "").strip()
                            if span.get("size", 10) >= 11 and (span.get("flags", 0) & 16 or txt.isupper()) and len(txt) > 3:
                                y_end = min(y_end, bbox.y0 - 4)
                                break
                                
        redact_rect = fitz.Rect(heading_bbox.x0, y_start, page.rect.width - 40, y_end)
        
        # Cleanly redact old text inside section region
        page.add_redact_annot(redact_rect, fill=None)  # None preserves background!
        page.apply_redactions()
        
        # Insert formatted new text
        formatted_text = "\n\n".join(new_content_paragraphs)
        rc = page.insert_textbox(
            redact_rect,
            formatted_text,
            fontsize=10,
            fontname="helv",
            color=(0.1, 0.1, 0.1),
            align=fitz.TEXT_ALIGN_LEFT
        )
        
        # rc < 0 indicates text overflowed bounding box
        overflow = rc < 0
        status_msg = "Content inserted successfully."
        if overflow:
            status_msg = "Warning: Updated content slightly exceeded the section region."
            
        output_bytes = self.doc.tobytes()
        return output_bytes, not overflow, status_msg
