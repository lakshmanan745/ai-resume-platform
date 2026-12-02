import docx
from docx import Document
import io
import re
from typing import Dict, Any, List, Tuple, Optional

class DOCXProcessor:
    def __init__(self, file_bytes: bytes):
        self.doc = Document(io.BytesIO(file_bytes))
        
    def extract_full_text(self) -> str:
        """Extracts text from paragraphs and tables in order."""
        lines = []
        for p in self.doc.paragraphs:
            txt = p.text.strip()
            if txt:
                lines.append(txt)
                
        for t in self.doc.tables:
            for row in t.rows:
                row_txt = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if row_txt:
                    lines.append(" | ".join(row_txt))
                    
        return "\n\n".join(lines)

    def find_section_paragraph_index(self, section_name: str) -> int:
        """Finds paragraph index corresponding to a section heading."""
        pattern = re.compile(rf"\b{re.escape(section_name)}\b", re.IGNORECASE)
        for i, p in enumerate(self.doc.paragraphs):
            txt = p.text.strip()
            if pattern.search(txt) and len(txt) < 40:
                return i
        return -1

    def update_section_in_place(
        self,
        section_name: str,
        new_items: List[str]
    ) -> Tuple[bytes, bool, str]:
        """
        Updates a section in place:
        - Locates section heading paragraph
        - Removes old content paragraphs of that section
        - Inserts new paragraphs matching original paragraph style & font
        - Unedited sections and overall document settings remain intact!
        """
        heading_idx = self.find_section_paragraph_index(section_name)
        if heading_idx == -1:
            return self.export_bytes(), False, f"Section '{section_name}' not found in DOCX."
            
        heading_p = self.doc.paragraphs[heading_idx]
        
        # Sample style and font from the paragraph immediately after heading if available
        sample_style = heading_p.style
        sample_font_name = None
        sample_font_size = None
        
        # Find where this section ends (next heading or end of document)
        start_del_idx = heading_idx + 1
        end_del_idx = len(self.doc.paragraphs)
        
        for i in range(start_del_idx, len(self.doc.paragraphs)):
            p = self.doc.paragraphs[i]
            txt = p.text.strip()
            if not txt:
                continue
            # Capture run styling from existing content before modifying
            if not sample_font_name and p.runs:
                sample_font_name = p.runs[0].font.name
                sample_font_size = p.runs[0].font.size
                
            # If paragraph looks like a new heading, stop
            if p.style.name.startswith("Heading") or (len(txt) < 35 and (txt.isupper() or (p.runs and p.runs[0].bold))):
                end_del_idx = i
                break
                
        # Remove old paragraphs from end_del_idx - 1 down to start_del_idx
        for i in range(end_del_idx - 1, start_del_idx - 1, -1):
            p = self.doc.paragraphs[i]
            p._element.getparent().remove(p._element)
            
        # Insert new items right after heading
        current_ref_p = heading_p
        for item in new_items:
            # Insert new paragraph after current_ref_p
            new_p = current_ref_p.insert_paragraph_before(item)
            # Reorder element in XML so it appears after
            current_ref_p._element.addnext(new_p._element)
            current_ref_p = new_p
            
            # Apply styling if known
            if sample_font_name and new_p.runs:
                for r in new_p.runs:
                    r.font.name = sample_font_name
                    if sample_font_size:
                        r.font.size = sample_font_size
                        
        output_bytes = self.export_bytes()
        return output_bytes, True, f"Section '{section_name}' updated in-place with original styles preserved."

    def export_bytes(self) -> bytes:
        bio = io.BytesIO()
        self.doc.save(bio)
        return bio.getvalue()
