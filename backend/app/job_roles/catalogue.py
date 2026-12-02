import json
import os
import re
from typing import List, Dict, Any, Optional
from app.core.config import settings

class JobRoleCatalogue:
    def __init__(self, data_path: Optional[str] = None):
        self.data_dir = data_path or settings.DATA_PATH
        self.roles_file = os.path.join(self.data_dir, "job_roles.json")
        self.roles: List[Dict[str, Any]] = []
        self.roles_by_id: Dict[str, Dict[str, Any]] = {}
        self._load_roles()

    def _load_roles(self):
        if os.path.exists(self.roles_file):
            with open(self.roles_file, "r", encoding="utf-8") as f:
                self.roles = json.load(f)
                for r in self.roles:
                    self.roles_by_id[r["id"]] = r

    def get_all_roles(self, category: Optional[str] = None, search: Optional[str] = None) -> List[Dict[str, Any]]:
        results = self.roles
        if category:
            results = [r for r in results if r.get("category", "").lower() == category.lower()]
            
        if search:
            query = search.lower().strip()
            filtered = []
            for r in results:
                title = r.get("title", "").lower()
                desc = r.get("description", "").lower()
                skills = [s.lower() for s in r.get("required_skills", []) + r.get("preferred_skills", [])]
                if query in title or query in desc or any(query in s for s in skills):
                    filtered.append(r)
            results = filtered
            
        return results

    def get_role_by_id(self, role_id: str) -> Optional[Dict[str, Any]]:
        return self.roles_by_id.get(role_id)

    def get_categories(self) -> List[str]:
        categories = sorted(list(set(r.get("category", "General") for r in self.roles)))
        return categories

    def create_custom_role(self, title: str, category: str = "Custom", required_skills: List[str] = None) -> Dict[str, Any]:
        """Creates an in-memory/extended custom job role for users with niche titles."""
        role_id = re.sub(r"[^\w-]", "-", title.lower()).strip("-")
        custom_role = {
            "id": f"custom-{role_id}",
            "title": title,
            "category": category,
            "description": f"Custom job role defined for {title}.",
            "experience_levels": ["Junior", "Mid-Level", "Senior"],
            "required_skills": required_skills or [],
            "preferred_skills": [],
            "responsibilities": [f"Fulfill core responsibilities expected of a {title}"],
            "related_roles": [],
            "suggested_learning": []
        }
        self.roles.append(custom_role)
        self.roles_by_id[custom_role["id"]] = custom_role
        return custom_role

job_catalogue = JobRoleCatalogue()
