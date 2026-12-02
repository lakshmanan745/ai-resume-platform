import re
import math
from typing import Dict, Any, List, Optional
from collections import Counter
from app.ai_providers.base import BaseAIProvider

STRONG_ACTION_VERBS = [
    "Architected", "Engineered", "Implemented", "Designed", "Streamlined",
    "Spearheaded", "Optimized", "Delivered", "Automated", "Deployed", "Developed"
]

WEAK_OPENERS = [
    (re.compile(r"^(?:responsible\s+for|handled|worked\s+on|helped\s+with|assisted\s+in)\s+", re.IGNORECASE), "Implemented and managed "),
    (re.compile(r"^(?:in\s+charge\s+of)\s+", re.IGNORECASE), "Led the execution of "),
    (re.compile(r"^(?:participated\s+in)\s+", re.IGNORECASE), "Collaborated actively on "),
    (re.compile(r"^(?:duties\s+included)\s+", re.IGNORECASE), "Executed ")
]

class RuleBasedAIProvider(BaseAIProvider):
    @property
    def provider_name(self) -> str:
        return "rule_based_fallback"

    def improve_summary(
        self,
        current_summary: Optional[str],
        target_role: str,
        user_skills: List[str],
        years_experience: Optional[str] = None
    ) -> str:
        """
        Generates an authentic, professional summary strictly referencing confirmed skills.
        Never fabricates degrees or unverified years.
        """
        top_skills = ", ".join(user_skills[:5]) if user_skills else "modern software engineering practices"
        role_label = target_role or "Software Professional"
        
        if current_summary and len(current_summary.split()) > 15:
            # Polish existing summary
            clean = current_summary.strip()
            if not clean.endswith("."):
                clean += "."
            return f"Results-driven {role_label} specializing in {top_skills}. {clean}"
        else:
            return (
                f"Dedicated {role_label} proficient in {top_skills}. "
                f"Focused on designing scalable solutions, championing code quality, and driving technical excellence."
            )

    def rewrite_bullet_points(
        self,
        bullet_points: List[str],
        target_role: str,
        target_skills: List[str]
    ) -> List[Dict[str, str]]:
        rewritten = []
        for bp in bullet_points:
            orig = bp.strip()
            if not orig:
                continue
                
            improved = orig
            # 1. Replace weak openers
            for pattern, replacement in WEAK_OPENERS:
                if pattern.search(improved):
                    improved = pattern.sub(replacement, improved)
                    break
                    
            # 2. Ensure initial capital
            if improved and improved[0].islower():
                improved = improved[0].upper() + improved[1:]
                
            # 3. Ensure trailing period
            if improved and not improved.endswith((".", "!", "?")):
                improved += "."
                
            rewritten.append({
                "original": orig,
                "suggested": improved,
                "explanation": "Strengthened phrasing with active action verbs and professional sentence casing."
            })
            
        return rewritten

    def generate_recommendations(
        self,
        resume_data: Dict[str, Any],
        target_role_info: Dict[str, Any],
        job_description_info: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        suggestions = []
        
        # 1. Contact Info Checks
        if not resume_data.get("linkedin_url"):
            suggestions.append({
                "section": "contact",
                "issue": "Missing LinkedIn Profile URL",
                "why_it_matters": "Over 85% of tech recruiters verify candidates via their LinkedIn profile before scheduling an interview.",
                "original_text": None,
                "suggested_text": "Add your verified LinkedIn profile URL to your contact header.",
                "priority": "high",
                "status": "pending",
                "supporting_facts": ["LinkedIn presence enhances recruiter trust and profile discoverability."]
            })
            
        if not resume_data.get("github_url") and "developer" in (target_role_info.get("title", "").lower()):
            suggestions.append({
                "section": "contact",
                "issue": "Missing GitHub Profile URL",
                "why_it_matters": "For software engineering and developer positions, public code samples demonstrate real-world implementation ability.",
                "original_text": None,
                "suggested_text": "Include your GitHub profile link highlighting your top open-source or academic repositories.",
                "priority": "medium",
                "status": "pending",
                "supporting_facts": ["Recruiters review GitHub for code clarity and version control familiarity."]
            })

        # 2. Summary Check
        summary = resume_data.get("summary", "")
        if not summary or len(summary.split()) < 15:
            suggested_sum = self.improve_summary(
                summary,
                target_role_info.get("title", ""),
                [s["canonical_name"] for s in resume_data.get("skills", [])]
            )
            suggestions.append({
                "section": "summary",
                "issue": "Weak or Missing Professional Summary",
                "why_it_matters": "A concise, targeted summary creates an immediate first impression in the 6-second initial scan by hiring managers.",
                "original_text": summary or "[No summary provided]",
                "suggested_text": suggested_sum,
                "priority": "high",
                "status": "pending",
                "supporting_facts": ["Summarizes your core strengths and aligns directly with the target job title."]
            })

        # 3. Missing Required Skills
        req_skills = target_role_info.get("required_skills", [])
        if job_description_info and job_description_info.get("required_skills"):
            req_skills = list(set(req_skills + job_description_info["required_skills"]))
            
        user_skills_set = {s["canonical_name"].lower() for s in resume_data.get("skills", [])}
        missing_skills = [s for s in req_skills if s.lower() not in user_skills_set]
        
        if missing_skills:
            top_missing = missing_skills[:4]
            suggestions.append({
                "section": "skills",
                "issue": f"Missing Core Requirements: {', '.join(top_missing)}",
                "why_it_matters": "These skills are core requirements for this position. If you possess hands-on experience with them, explicitly confirm them.",
                "original_text": None,
                "suggested_text": f"If verified, add {', '.join(top_missing)} into your Technical Skills section.",
                "priority": "high",
                "status": "pending",
                "supporting_facts": [f"Target role '{target_role_info.get('title')}' lists these skills as foundational."]
            })

        # 4. Experience Bullets Check
        experiences = resume_data.get("experience", [])
        for exp in experiences:
            bullets = exp.get("bullet_points", [])
            for bp in bullets:
                if any(bp.lower().startswith(w) for w in ["responsible for", "helped with", "worked on"]):
                    rewritten = self.rewrite_bullet_points([bp], target_role_info.get("title", ""), [])
                    if rewritten:
                        suggestions.append({
                            "section": "experience",
                            "issue": "Passive Wording in Experience Bullet",
                            "why_it_matters": "Passive verbs obscure your individual contribution and technical ownership.",
                            "original_text": bp,
                            "suggested_text": rewritten[0]["suggested"],
                            "priority": "medium",
                            "status": "pending",
                            "supporting_facts": ["Action verbs emphasize leadership, execution, and engineering initiative."]
                        })

        return suggestions

    def compute_semantic_similarity(self, text_a: str, text_b: str) -> float:
        """
        Token-level cosine similarity with term frequency weighting.
        Returns score from 0.0 to 1.0.
        """
        if not text_a or not text_b:
            return 0.0
            
        words_a = re.findall(r"\b\w{3,}\b", text_a.lower())
        words_b = re.findall(r"\b\w{3,}\b", text_b.lower())
        
        if not words_a or not words_b:
            return 0.0
            
        counter_a = Counter(words_a)
        counter_b = Counter(words_b)
        
        all_words = set(counter_a.keys()).union(set(counter_b.keys()))
        
        dot_product = sum(counter_a[w] * counter_b[w] for w in all_words)
        magnitude_a = math.sqrt(sum(count ** 2 for count in counter_a.values()))
        magnitude_b = math.sqrt(sum(count ** 2 for count in counter_b.values()))
        
        if magnitude_a == 0 or magnitude_b == 0:
            return 0.0
            
        similarity = dot_product / (magnitude_a * magnitude_b)
        return min(1.0, max(0.0, round(similarity, 3)))
