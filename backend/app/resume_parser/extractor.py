import re
from typing import Dict, Any, List, Optional
from app.skill_extraction.taxonomy import taxonomy_service

# Standard section header regex patterns
SECTION_PATTERNS = {
    "summary": re.compile(r"^(?:professional\s+)?(?:summary|profile|about\s+me|objective)\b", re.IGNORECASE),
    "experience": re.compile(r"^(?:work\s+|professional\s+)?(?:experience|employment|work\s+history)\b", re.IGNORECASE),
    "education": re.compile(r"^(?:education|academic\s+background|academics)\b", re.IGNORECASE),
    "skills": re.compile(r"^(?:technical\s+|core\s+)?(?:skills|technologies|proficiencies|competencies)\b", re.IGNORECASE),
    "projects": re.compile(r"^(?:personal\s+|academic\s+|key\s+)?(?:projects)\b", re.IGNORECASE),
    "certifications": re.compile(r"^(?:certifications|licenses|certificates)\b", re.IGNORECASE),
    "achievements": re.compile(r"^(?:achievements|awards|honors)\b", re.IGNORECASE)
}

EMAIL_REGEX = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b")
PHONE_REGEX = re.compile(r"(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}")
LINKEDIN_REGEX = re.compile(r"(?:https?:\/\/)?(?:www\.)?linkedin\.com\/in\/([A-Za-z0-9_-]+)", re.IGNORECASE)
GITHUB_REGEX = re.compile(r"(?:https?:\/\/)?(?:www\.)?github\.com\/([A-Za-z0-9_-]+)", re.IGNORECASE)
PORTFOLIO_REGEX = re.compile(r"(?:https?:\/\/)?(?:www\.)?([a-zA-Z0-9-]+\.(?:dev|io|me|com|org|net)(?:\/[^\s]*)?)", re.IGNORECASE)

class ResumeExtractor:
    def __init__(self, raw_text: str):
        self.raw_text = raw_text
        self.lines = [line.strip() for line in raw_text.split("\n") if line.strip()]

    def extract_all(self) -> Dict[str, Any]:
        """Runs the complete extraction pipeline and returns structured data."""
        contact_info = self._extract_contact_info()
        sections = self._partition_sections()
        
        # Parse individual sections
        skills = taxonomy_service.extract_skills_from_text(self.raw_text)
        summary = sections.get("summary", "")
        experience = self._parse_experience(sections.get("experience", ""))
        education = self._parse_education(sections.get("education", ""))
        projects = self._parse_projects(sections.get("projects", ""))
        certifications = self._parse_certifications(sections.get("certifications", ""))

        return {
            "full_name": contact_info.get("full_name"),
            "email": contact_info.get("email"),
            "phone": contact_info.get("phone"),
            "location": contact_info.get("location"),
            "linkedin_url": contact_info.get("linkedin_url"),
            "github_url": contact_info.get("github_url"),
            "portfolio_url": contact_info.get("portfolio_url"),
            "summary": summary,
            "skills": skills,
            "experience": experience,
            "education": education,
            "projects": projects,
            "certifications": certifications,
            "raw_sections": sections
        }

    def _extract_contact_info(self) -> Dict[str, Optional[str]]:
        info = {
            "full_name": None,
            "email": None,
            "phone": None,
            "location": None,
            "linkedin_url": None,
            "github_url": None,
            "portfolio_url": None
        }

        # 1. Email
        email_match = EMAIL_REGEX.search(self.raw_text)
        if email_match:
            info["email"] = email_match.group(0)

        # 2. Phone
        phone_match = PHONE_REGEX.search(self.raw_text)
        if phone_match:
            info["phone"] = phone_match.group(0)

        # 3. LinkedIn
        li_match = LINKEDIN_REGEX.search(self.raw_text)
        if li_match:
            info["linkedin_url"] = f"https://linkedin.com/in/{li_match.group(1)}"

        # 4. GitHub
        gh_match = GITHUB_REGEX.search(self.raw_text)
        if gh_match:
            info["github_url"] = f"https://github.com/{gh_match.group(1)}"

        # 5. Full Name (from top lines)
        for line in self.lines[:6]:
            # Skip if contains email, phone, links, or common header words
            if EMAIL_REGEX.search(line) or PHONE_REGEX.search(line) or "linkedin" in line.lower() or "github" in line.lower():
                continue
            if re.search(r"\b(resume|curriculum\s+vitae|cv)\b", line, re.IGNORECASE):
                continue
            words = line.split()
            if 2 <= len(words) <= 4 and all(w[0].isupper() for w in words if w.isalpha()):
                info["full_name"] = line
                break
                
        # 6. Location heuristic (e.g. City, State or City, Country near contact info)
        for line in self.lines[:8]:
            if line == info.get("full_name"):
                continue
            loc_match = re.search(r"\b([A-Z][a-zA-Z\s]+,\s*[A-Z]{2,}|[A-Z][a-zA-Z\s]+,\s*[A-Za-z\s]+)\b", line)
            if loc_match and not "@" in line and not "http" in line:
                info["location"] = loc_match.group(0).strip()
                break

        return info

    def _partition_sections(self) -> Dict[str, str]:
        """Partitions document text into labeled sections based on standard headers."""
        sections: Dict[str, List[str]] = {}
        current_section = "header"
        
        for line in self.lines:
            matched_section = None
            # Check if line matches a known section header
            if len(line) < 45 and not line.endswith("."):
                for sec_key, pattern in SECTION_PATTERNS.items():
                    if pattern.search(line):
                        matched_section = sec_key
                        break
                        
            if matched_section:
                current_section = matched_section
                if current_section not in sections:
                    sections[current_section] = []
            else:
                if current_section not in sections:
                    sections[current_section] = []
                sections[current_section].append(line)
                
        # Combine lines per section
        return {sec: "\n".join(lines).strip() for sec, lines in sections.items() if lines}

    def _parse_experience(self, section_text: str) -> List[Dict[str, Any]]:
        """Parses experience entries and bullets."""
        if not section_text:
            return []
            
        experiences = []
        entries = re.split(r"\n(?=[A-Z0-9][\w\s&.,-]+\s*(?:[-–|]|\bat\b)\s*[\w\s&.,-]+|\d{4}\b)", section_text)
        
        date_pattern = re.compile(
            r"((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|January|February|March|April|May|June|July|August|September|October|November|December)?\s*\d{4}\s*(?:-|–|to)\s*(?:Present|Current|\d{4}))",
            re.IGNORECASE
        )
        
        for block in entries:
            lines = [l.strip() for l in block.split("\n") if l.strip()]
            if not lines:
                continue
                
            first_line = lines[0]
            dates = date_pattern.findall(block)
            date_str = dates[0] if dates else None
            
            # Extract bullets (lines starting with -, *, • or indented)
            bullets = []
            for l in lines[1:]:
                cleaned = re.sub(r"^[\s\-*•·▪]+\s*", "", l)
                if len(cleaned) > 10:
                    bullets.append(cleaned)
                    
            experiences.append({
                "company": first_line,
                "role": lines[1] if len(lines) > 1 and not lines[1].startswith(("-", "•", "*")) else first_line,
                "location": None,
                "start_date": date_str,
                "end_date": None,
                "is_current": "present" in (date_str or "").lower(),
                "bullet_points": bullets
            })
            
        return experiences[:6]

    def _parse_education(self, section_text: str) -> List[Dict[str, Any]]:
        if not section_text:
            return []
            
        degrees = []
        lines = [l.strip() for l in section_text.split("\n") if l.strip()]
        degree_patterns = re.compile(r"\b(B\.S\.|B\.A\.|B\.Tech|Bachelor|M\.S\.|M\.A\.|M\.Tech|Master|Ph\.D\.|Associate|Diploma)\b", re.IGNORECASE)
        
        current_inst = None
        for line in lines:
            if degree_patterns.search(line):
                year_match = re.search(r"\b(20\d{2}|19\d{2})\b", line)
                year = year_match.group(0) if year_match else None
                degrees.append({
                    "institution": current_inst or "University / Institution",
                    "degree": line,
                    "field_of_study": None,
                    "graduation_year": year,
                    "gpa": None
                })
            else:
                current_inst = line
                
        if not degrees and lines:
            # Fallback if structure didn't match standard acronyms
            degrees.append({
                "institution": lines[0],
                "degree": lines[1] if len(lines) > 1 else "Degree",
                "field_of_study": None,
                "graduation_year": None,
                "gpa": None
            })
            
        return degrees[:4]

    def _parse_projects(self, section_text: str) -> List[Dict[str, Any]]:
        if not section_text:
            return []
            
        projects = []
        entries = re.split(r"\n(?=[A-Z0-9][\w\s&.,-]{2,40}(?::|[-–|]))", section_text)
        
        for block in entries:
            lines = [l.strip() for l in block.split("\n") if l.strip()]
            if not lines:
                continue
            title = lines[0]
            bullets = [re.sub(r"^[\s\-*•·▪]+\s*", "", l) for l in lines[1:] if len(l) > 10]
            
            # Extract technologies mentioned
            project_skills = taxonomy_service.extract_skills_from_text(block)
            techs = [s["canonical_name"] for s in project_skills]
            
            projects.append({
                "title": title,
                "description": lines[1] if len(lines) > 1 and not lines[1].startswith(("-", "•", "*")) else None,
                "technologies": techs[:8],
                "link": None,
                "bullet_points": bullets
            })
            
        return projects[:6]

    def _parse_certifications(self, section_text: str) -> List[Dict[str, Any]]:
        if not section_text:
            return []
        certs = []
        for line in section_text.split("\n"):
            cleaned = re.sub(r"^[\s\-*•·▪]+\s*", "", line).strip()
            if len(cleaned) > 3:
                certs.append({
                    "name": cleaned,
                    "issuer": None,
                    "issue_date": None,
                    "credential_id": None
                })
        return certs[:8]
