from app.skill_extraction.taxonomy import taxonomy_service

def test_exact_skill_match():
    text = "We built scalable APIs using Python and PostgreSQL."
    skills = taxonomy_service.extract_skills_from_text(text)
    skill_names = [s["canonical_name"] for s in skills]
    assert "Python" in skill_names
    assert "PostgreSQL" in skill_names

def test_alias_normalization():
    text = "Developed frontend with JS and TS, storing state in Postgres and using ML models."
    skills = taxonomy_service.extract_skills_from_text(text)
    skill_names = [s["canonical_name"] for s in skills]
    assert "JavaScript" in skill_names
    assert "TypeScript" in skill_names
    assert "PostgreSQL" in skill_names
    assert "Machine Learning" in skill_names

def test_case_insensitive_matching():
    text = "Proficient in dOcKeR, kUbErNeTeS, and gIt."
    skills = taxonomy_service.extract_skills_from_text(text)
    skill_names = [s["canonical_name"] for s in skills]
    assert "Docker" in skill_names
    assert "Kubernetes" in skill_names
    assert "Git" in skill_names

def test_word_boundary_isolation():
    # 'Cover' should NOT match 'C'
    # 'React' should NOT match 'R'
    # 'Good' should NOT match 'Go'
    text = "Cover letters are good for reviewing."
    skills = taxonomy_service.extract_skills_from_text(text)
    skill_names = [s["canonical_name"] for s in skills]
    assert "C" not in skill_names
    assert "Go" not in skill_names
    assert "R" not in skill_names

def test_isolated_c_language_match():
    text = "Implemented low-level operating system drivers in C and C++."
    skills = taxonomy_service.extract_skills_from_text(text)
    skill_names = [s["canonical_name"] for s in skills]
    assert "C" in skill_names
    assert "C++" in skill_names

def test_evidence_snippet_extraction():
    text = "Designed and deployed containerized microservices using Docker on AWS."
    skills = taxonomy_service.extract_skills_from_text(text)
    docker_skill = next((s for s in skills if s["canonical_name"] == "Docker"), None)
    assert docker_skill is not None
    assert "microservices using Docker on AWS" in docker_skill["source_snippet"]
