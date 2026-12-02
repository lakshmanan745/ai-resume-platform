import re
from typing import Dict, Any, List, Optional
from app.skill_extraction.taxonomy import taxonomy_service

PREFERRED_KEYWORDS = [
    "nice to have", "preferred", "plus", "bonus", "desirable",
    "good to have", "optional", "advantageous", "ideal"
]

REQUIRED_KEYWORDS = [
    "must have", "required", "requirement", "minimum", "essential",
    "mandatory", "qualifications", "needed"
]

YEARS_EXP_REGEX = re.compile(r"(\d+(?:\s*(?:-|to)\s*\d+)?\+?\s*(?:years?|yrs?)(?:\s+of)?(?:\s+experience)?)", re.IGNORECASE)

class JobDescriptionAnalyzer:
    def analyze(
        self,
        text: str,
        job_title: Optional[str] = None,
        company_name: Optional[str] = None,
        experience_level: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Extracts structured requirements from JD:
        - Required vs Preferred skills
        - Experience years
        - Key responsibilities
        - Keywords
        """
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        
        # 1. Extract all recognized skills
        extracted_skills = taxonomy_service.extract_skills_from_text(text)
        
        # 2. Partition into Required vs Preferred
        required_skills: List[str] = []
        preferred_skills: List[str] = []
        
        # Partition text into sections if headers exist
        lower_text = text.lower()
        pref_split = re.split(r"\b(?:nice\s+to\s+have|preferred|bonus|plus|optional)\b", lower_text, maxsplit=1)
        has_pref_section = len(pref_split) > 1
        pref_section_text = pref_split[1] if has_pref_section else ""
        req_section_text = pref_split[0] if has_pref_section else lower_text
        
        for skill_item in extracted_skills:
            skill_name = skill_item["canonical_name"]
            skill_lower = skill_name.lower()
            snippet = skill_item["source_snippet"].lower()
            
            # Check if skill appears in preferred section or near preferred keywords
            is_pref = (has_pref_section and skill_lower in pref_section_text) or any(k in snippet for k in PREFERRED_KEYWORDS)
            is_req = any(k in snippet for k in REQUIRED_KEYWORDS)
            
            if is_pref and not is_req:
                if skill_name not in preferred_skills:
                    preferred_skills.append(skill_name)
            else:
                if skill_name not in required_skills:
                    required_skills.append(skill_name)
                
        # If all ended up required and there are many, categorize top as required and rest as preferred
        if len(required_skills) > 8 and not preferred_skills:
            preferred_skills = required_skills[7:]
            required_skills = required_skills[:7]

        # 3. Detect Years of Experience
        years_match = YEARS_EXP_REGEX.findall(text)
        exp_years = years_match[0] if years_match else None
        
        # 4. Extract Responsibilities
        responsibilities = []
        in_resp_section = False
        for line in lines:
            if re.search(r"\b(responsibilities|duties|what you will do|role overview)\b", line, re.IGNORECASE):
                in_resp_section = True
                continue
            if in_resp_section:
                if re.search(r"\b(requirements|qualifications|what we look for)\b", line, re.IGNORECASE):
                    in_resp_section = False
                    continue
                clean_bullet = re.sub(r"^[\s\-*•·▪]+\s*", "", line)
                if len(clean_bullet) > 15:
                    responsibilities.append(clean_bullet)
                    
        # 5. Extract Keywords
        words = re.findall(r"\b[A-Za-z]{3,}\b", text)
        from collections import Counter
        common_words = {"the", "and", "for", "with", "that", "this", "from", "have", "will", "our", "team", "work", "you", "are"}
        filtered_words = [w.capitalize() for w in words if w.lower() not in common_words]
        top_keywords = [word for word, count in Counter(filtered_words).most_common(15)]
        
        return {
            "job_title": job_title,
            "company_name": company_name,
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "responsibilities": responsibilities[:8],
            "extracted_keywords": top_keywords,
            "experience_years_detected": exp_years
        }

jd_analyzer = JobDescriptionAnalyzer()
