import json
import re
import os
from typing import List, Dict, Any, Set, Tuple, Optional
from app.core.config import settings

class SkillTaxonomyService:
    def __init__(self, data_path: Optional[str] = None):
        self.data_dir = data_path or settings.DATA_PATH
        self.skills_file = os.path.join(self.data_dir, "skills_taxonomy.json")
        self.aliases_file = os.path.join(self.data_dir, "aliases.json")
        self.job_roles_file = os.path.join(self.data_dir, "job_roles.json")
        
        self.taxonomy: List[Dict[str, Any]] = []
        self.aliases_map: Dict[str, str] = {}
        self.canonical_names: Set[str] = set()
        self.category_by_skill: Dict[str, str] = {}
        self.compiled_patterns: List[Tuple[str, re.Pattern, str]] = []
        
        self._load_data()
        self._compile_patterns()

    def _load_data(self):
        if os.path.exists(self.skills_file):
            with open(self.skills_file, "r", encoding="utf-8") as f:
                self.taxonomy = json.load(f)
                for item in self.taxonomy:
                    name = item["name"]
                    cat = item.get("category", "General")
                    self.canonical_names.add(name)
                    self.category_by_skill[name] = cat
                    
        if os.path.exists(self.aliases_file):
            with open(self.aliases_file, "r", encoding="utf-8") as f:
                self.aliases_map = json.load(f)

    def _compile_patterns(self):
        """
        Precompiles regex patterns for boundary-aware matching.
        Prevents substring false positives:
        e.g., 'C' only matches isolated words, not inside 'React' or 'CSS'.
        'Go' only matches isolated words, not inside 'Good' or 'Django'.
        """
        patterns = []
        # Sort by term length descending so multi-word skills ('Spring Boot', 'Next.js') match before single words
        all_terms = sorted(self.aliases_map.keys(), key=lambda t: len(t), reverse=True)
        
        for term in all_terms:
            canonical = self.aliases_map[term]
            category = self.category_by_skill.get(canonical, "General")
            
            # Special regex escaping
            escaped = re.escape(term)
            
            # Handle terms with dots or symbols like C++, C#, .NET, Next.js, Node.js
            if term in ["c++", "c#", ".net", "next.js", "node.js", "vue.js", "nest.js"]:
                pattern_str = rf"(?<!\w){escaped}(?!\w)"
            elif len(term) <= 2:
                # Very short terms like 'c', 'r', 'go', 'js', 'ts' require strict word boundaries and case-awareness
                pattern_str = rf"\b{escaped}\b"
            else:
                pattern_str = rf"\b{escaped}\b"
                
            try:
                regex = re.compile(pattern_str, re.IGNORECASE)
                patterns.append((canonical, regex, category))
            except re.error:
                continue
                
        self.compiled_patterns = patterns

    def extract_skills_from_text(self, text: str) -> List[Dict[str, Any]]:
        """
        Extracts matched skills with canonical name, category, and source evidence.
        """
        if not text:
            return []
            
        found_skills: Dict[str, Dict[str, Any]] = {}
        
        for canonical, regex, category in self.compiled_patterns:
            if canonical in found_skills:
                continue
                
            match = regex.search(text)
            if match:
                # If term is very short (e.g. 'c' or 'go' or 'r'), ensure it's capitalized properly in raw text
                raw_matched_text = match.group(0)
                if len(raw_matched_text) <= 2 and not raw_matched_text.isupper() and canonical.isupper():
                    continue
                    
                # Extract surrounding snippet as evidence
                start = max(0, match.start() - 25)
                end = min(len(text), match.end() + 25)
                snippet = text[start:end].replace("\n", " ").strip()
                
                found_skills[canonical] = {
                    "canonical_name": canonical,
                    "category": category,
                    "confidence": 0.95,
                    "source_snippet": f"...{snippet}...",
                    "is_verified": True,
                    "user_confirmed": True
                }
                
        return list(found_skills.values())

    def get_canonical_skill(self, term: str) -> str:
        """Returns canonical skill name if known, else original title-cased."""
        normalized = term.lower().strip()
        return self.aliases_map.get(normalized, term.strip().title())

    def get_all_skills(self) -> List[Dict[str, Any]]:
        return self.taxonomy

taxonomy_service = SkillTaxonomyService()
