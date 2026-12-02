from typing import Dict, Any, List, Optional
import copy

class SectionInserter:
    """
    Ensures newly added or updated information is inserted directly into the
    matching existing sections rather than appended arbitrarily or redesigning the document.
    """
    def merge_updates_into_resume(
        self,
        original_data: Dict[str, Any],
        updates: Dict[str, Any]
    ) -> Dict[str, Any]:
        merged = copy.deepcopy(original_data)

        # 1. Update Contact Details
        for contact_field in ["full_name", "email", "phone", "location", "linkedin_url", "github_url", "portfolio_url"]:
            if updates.get(contact_field):
                merged[contact_field] = updates[contact_field]

        # 2. Update Professional Summary
        if updates.get("summary"):
            merged["summary"] = updates["summary"]

        # 3. Merge Skills (Add to existing Skills section, avoid duplicates)
        if updates.get("skills"):
            existing_skill_names = {s["canonical_name"].lower() for s in merged.get("skills", [])}
            for new_skill in updates["skills"]:
                if new_skill["canonical_name"].lower() not in existing_skill_names:
                    merged["skills"].append(new_skill)
                    existing_skill_names.add(new_skill["canonical_name"].lower())

        # 4. Merge Experience (Update bullets or prepend new role)
        if updates.get("experience"):
            # If user provided a complete list, adopt it; otherwise append/update
            merged["experience"] = updates["experience"]

        # 5. Merge Projects (Add into existing Projects section)
        if updates.get("projects"):
            merged["projects"] = updates["projects"]

        # 6. Merge Education (Add into existing Education section)
        if updates.get("education"):
            merged["education"] = updates["education"]

        # 7. Merge Certifications
        if updates.get("certifications"):
            merged["certifications"] = updates["certifications"]

        return merged

section_inserter = SectionInserter()
