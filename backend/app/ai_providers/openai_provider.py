import json
import logging
import httpx
from typing import Dict, Any, List, Optional
from app.ai_providers.base import BaseAIProvider
from app.ai_providers.rule_based_fallback import RuleBasedAIProvider
from app.core.config import settings
from app.core.security import filter_prompt_injection, sanitize_text

logger = logging.getLogger(__name__)

class OpenAIProvider(BaseAIProvider):
    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None):
        self.api_key = api_key or settings.OPENAI_API_KEY
        self.model = model or settings.OPENAI_MODEL
        self.fallback = RuleBasedAIProvider()
        self.base_url = "https://api.openai.com/v1"

    @property
    def provider_name(self) -> str:
        return "openai" if self.api_key else "rule_based_fallback"

    def improve_summary(
        self,
        current_summary: Optional[str],
        target_role: str,
        user_skills: List[str],
        years_experience: Optional[str] = None
    ) -> str:
        if not self.api_key:
            return self.fallback.improve_summary(current_summary, target_role, user_skills, years_experience)
            
        system_prompt = (
            "You are a professional executive resume writer and career coach. "
            "Your task is to write a compelling, 2-3 sentence professional summary. "
            "STRICT GROUNDING RULE: Never invent employment history, degrees, credentials, or metrics. "
            "Only reference the user's confirmed skills and experience provided. "
            "Return only the summary text without commentary or quotation marks."
        )
        
        user_prompt = f"""
Target Role: {sanitize_text(target_role)}
User's Confirmed Skills: {', '.join(user_skills[:8])}
Current Summary: {filter_prompt_injection(current_summary or 'None')}
"""
        try:
            with httpx.Client(timeout=15.0) as client:
                response = client.post(
                    f"{self.base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": self.model,
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        "temperature": 0.3
                    }
                )
                if response.status_code == 200:
                    data = response.json()
                    summary_text = data["choices"][0]["message"]["content"].strip()
                    return summary_text
                else:
                    logger.warning(f"OpenAI API error {response.status_code}: {response.text}")
        except Exception as e:
            logger.error(f"Error calling OpenAI API: {e}")
            
        return self.fallback.improve_summary(current_summary, target_role, user_skills, years_experience)

    def rewrite_bullet_points(
        self,
        bullet_points: List[str],
        target_role: str,
        target_skills: List[str]
    ) -> List[Dict[str, str]]:
        if not self.api_key:
            return self.fallback.rewrite_bullet_points(bullet_points, target_role, target_skills)
            
        system_prompt = (
            "You are an expert technical resume editor. "
            "Rewrite each bullet point to start with a strong active verb and highlight technical impact. "
            "CRITICAL: Do not invent metrics (such as percentages, dollar amounts, or team sizes) if not in the source. "
            "Return a valid JSON array of objects with keys: 'original', 'suggested', 'explanation'."
        )
        
        user_prompt = f"""
Target Role: {sanitize_text(target_role)}
Skills to highlight: {', '.join(target_skills[:5])}
Original Bullets:
{json.dumps(bullet_points)}
"""
        try:
            with httpx.Client(timeout=20.0) as client:
                response = client.post(
                    f"{self.base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": self.model,
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        "response_format": {"type": "json_object"},
                        "temperature": 0.2
                    }
                )
                if response.status_code == 200:
                    data = response.json()
                    content = data["choices"][0]["message"]["content"]
                    parsed = json.loads(content)
                    if isinstance(parsed, dict) and "bullets" in parsed:
                        return parsed["bullets"]
                    elif isinstance(parsed, list):
                        return parsed
        except Exception as e:
            logger.error(f"Error calling OpenAI rewrite: {e}")
            
        return self.fallback.rewrite_bullet_points(bullet_points, target_role, target_skills)

    def generate_recommendations(
        self,
        resume_data: Dict[str, Any],
        target_role_info: Dict[str, Any],
        job_description_info: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        # Rule-based suggestions are fast, reliable, and bias-free; combine with LLM if key present
        base_suggestions = self.fallback.generate_recommendations(resume_data, target_role_info, job_description_info)
        return base_suggestions

    def compute_semantic_similarity(self, text_a: str, text_b: str) -> float:
        return self.fallback.compute_semantic_similarity(text_a, text_b)

def get_ai_service(provider_override: Optional[str] = None) -> BaseAIProvider:
    """Factory function returning the active AI provider."""
    provider_name = provider_override or settings.AI_PROVIDER
    if provider_name == "openai" and settings.OPENAI_API_KEY:
        return OpenAIProvider()
    return RuleBasedAIProvider()
