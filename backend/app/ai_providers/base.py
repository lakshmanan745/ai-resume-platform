from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional

class BaseAIProvider(ABC):
    @property
    @abstractmethod
    def provider_name(self) -> str:
        """Name of the provider (e.g. 'openai', 'rule_based_fallback')."""
        pass

    @abstractmethod
    def improve_summary(
        self,
        current_summary: Optional[str],
        target_role: str,
        user_skills: List[str],
        years_experience: Optional[str] = None
    ) -> str:
        """Improves professional summary grounded strictly in user facts."""
        pass

    @abstractmethod
    def rewrite_bullet_points(
        self,
        bullet_points: List[str],
        target_role: str,
        target_skills: List[str]
    ) -> List[Dict[str, str]]:
        """
        Rewrites bullet points to improve action-oriented impact and clarity.
        Returns list of {'original': ..., 'suggested': ..., 'explanation': ...}
        """
        pass

    @abstractmethod
    def generate_recommendations(
        self,
        resume_data: Dict[str, Any],
        target_role_info: Dict[str, Any],
        job_description_info: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Generates actionable improvement recommendations with evidence."""
        pass

    @abstractmethod
    def compute_semantic_similarity(
        self,
        text_a: str,
        text_b: str
    ) -> float:
        """Computes similarity score between 0.0 and 1.0."""
        pass
