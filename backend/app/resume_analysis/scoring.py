from typing import Dict, Any, List, Optional
from app.core.config import settings
from app.ai_providers.openai_provider import get_ai_service

class ATSScoringEngine:
    def __init__(self, weights: Optional[Dict[str, float]] = None):
        self.weights = weights or {
            "skills": settings.WEIGHT_REQUIRED_SKILLS,
            "experience": settings.WEIGHT_EXPERIENCE,
            "projects": settings.WEIGHT_PROJECTS,
            "keywords": settings.WEIGHT_KEYWORDS,
            "education": settings.WEIGHT_EDUCATION,
            "readability": settings.WEIGHT_READABILITY
        }
        self._validate_weights()

    def _validate_weights(self):
        total = sum(self.weights.values())
        if not (0.99 <= total <= 1.01):
            raise ValueError(f"Scoring weights must sum to 1.0, got {total}")

    def evaluate(
        self,
        resume_data: Dict[str, Any],
        target_role: Dict[str, Any],
        job_description: Optional[Dict[str, Any]] = None,
        provider_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Calculates explainable ATS compatibility score across 6 weighted dimensions.
        Completely free from bias regarding age, gender, gaps, or protected attributes.
        """
        ai_service = get_ai_service(provider_name)
        
        # 1. Skills Evaluation (40%)
        user_skills = {s["canonical_name"].lower(): s for s in resume_data.get("skills", [])}
        req_skills = target_role.get("required_skills", [])
        if job_description and job_description.get("required_skills"):
            req_skills = list(set(req_skills + job_description["required_skills"]))
            
        matched_skills = []
        missing_skills = []
        
        for req in req_skills:
            if req.lower() in user_skills:
                matched_skills.append({
                    "skill": req,
                    "type": "exact",
                    "category": user_skills[req.lower()].get("category", "General"),
                    "source_snippet": user_skills[req.lower()].get("source_snippet")
                })
            else:
                missing_skills.append({
                    "skill": req,
                    "importance": "high"
                })
                
        skill_match_ratio = (len(matched_skills) / len(req_skills)) if req_skills else 1.0
        skills_score = round(min(100.0, skill_match_ratio * 100), 1)

        # 2. Experience Relevance (20%)
        experiences = resume_data.get("experience", [])
        all_exp_text = " ".join([
            f"{e.get('company', '')} {e.get('role', '')} {' '.join(e.get('bullet_points', []))}"
            for e in experiences
        ])
        role_resp_text = " ".join(target_role.get("responsibilities", []))
        if job_description and job_description.get("responsibilities"):
            role_resp_text += " " + " ".join(job_description["responsibilities"])
            
        exp_similarity = ai_service.compute_semantic_similarity(all_exp_text, role_resp_text)
        # Base credit if candidate has experiences with bullets
        base_exp = 50.0 if experiences else 20.0
        experience_score = round(min(100.0, base_exp + (exp_similarity * 50.0)), 1)

        # 3. Project Relevance (15%)
        projects = resume_data.get("projects", [])
        proj_techs = set()
        for p in projects:
            for t in p.get("technologies", []):
                proj_techs.add(t.lower())
                
        matched_proj_skills = [s for s in req_skills if s.lower() in proj_techs]
        if projects:
            proj_ratio = len(matched_proj_skills) / max(1, len(req_skills) // 2)
            project_score = round(min(100.0, 50.0 + (proj_ratio * 50.0)), 1)
        else:
            project_score = 40.0 if experiences else 25.0

        # 4. Keyword Coverage (10%)
        full_resume_text = (
            f"{resume_data.get('summary', '')} {all_exp_text} "
            f"{' '.join([p.get('title', '') for p in projects])}"
        )
        target_keywords = set(target_role.get("required_skills", []) + target_role.get("preferred_skills", []))
        if job_description and job_description.get("extracted_keywords"):
            target_keywords.update(job_description["extracted_keywords"])
            
        found_kw_count = sum(1 for kw in target_keywords if kw.lower() in full_resume_text.lower())
        kw_ratio = (found_kw_count / len(target_keywords)) if target_keywords else 1.0
        keyword_score = round(min(100.0, kw_ratio * 100), 1)

        # 5. Education & Certifications (10%)
        education = resume_data.get("education", [])
        certs = resume_data.get("certifications", [])
        edu_score = 60.0  # Fair default base for all candidates
        if education:
            edu_score += 25.0
        if certs:
            edu_score += 15.0
        education_score = min(100.0, edu_score)

        # 6. Readability & Structure Quality (5%)
        readability_score = 80.0
        if resume_data.get("email") and resume_data.get("phone"):
            readability_score += 10.0
        if resume_data.get("summary") and len(resume_data["summary"].split()) >= 15:
            readability_score += 10.0
        readability_score = min(100.0, readability_score)

        # Overall Weighted Score
        overall = (
            skills_score * self.weights["skills"] +
            experience_score * self.weights["experience"] +
            project_score * self.weights["projects"] +
            keyword_score * self.weights["keywords"] +
            education_score * self.weights["education"] +
            readability_score * self.weights["readability"]
        )
        overall_score = round(min(100.0, max(0.0, overall)), 1)

        # Quality Warnings
        warnings = []
        if not resume_data.get("summary"):
            warnings.append({
                "type": "missing_summary",
                "severity": "medium",
                "message": "Adding a targeted 2-3 sentence summary helps recruiters quickly identify your specialization."
            })
        if len(missing_skills) > 4:
            warnings.append({
                "type": "skills_gap",
                "severity": "high",
                "message": f"{len(missing_skills)} core technical skills required for {target_role.get('title')} were not detected in the resume."
            })
        if not resume_data.get("linkedin_url"):
            warnings.append({
                "type": "missing_linkedin",
                "severity": "low",
                "message": "Include your LinkedIn profile link to facilitate recruiter verification."
            })

        return {
            "overall_score": overall_score,
            "score_breakdown": {
                "skills": skills_score,
                "experience": experience_score,
                "projects": project_score,
                "keywords": keyword_score,
                "education": education_score,
                "readability": readability_score
            },
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "keywords_detected": [kw for kw in target_keywords if kw.lower() in full_resume_text.lower()][:15],
            "warnings": warnings,
            "scoring_weights": self.weights,
            "disclaimer": "Estimated ATS-style compatibility score calculated from verified extracted content. Does not reproduce any commercial ATS algorithm."
        }

ats_scorer = ATSScoringEngine()
