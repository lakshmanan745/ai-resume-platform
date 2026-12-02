import pytest
from app.resume_analysis.scoring import ATSScoringEngine
from app.job_roles.catalogue import job_catalogue

def test_weight_validation_error():
    # Invalid weights not summing to 1.0
    bad_weights = {
        "skills": 0.5,
        "experience": 0.5,
        "projects": 0.5,  # Sum = 1.5
        "keywords": 0.0,
        "education": 0.0,
        "readability": 0.0
    }
    with pytest.raises(ValueError):
        ATSScoringEngine(bad_weights)

def test_ats_score_evaluation():
    engine = ATSScoringEngine()
    role = job_catalogue.get_role_by_id("fullstack-developer")
    
    resume_data = {
        "summary": "Full-stack developer with 3 years building React, Node.js, and SQL applications.",
        "skills": [
            {"canonical_name": "JavaScript", "category": "Programming Languages"},
            {"canonical_name": "TypeScript", "category": "Programming Languages"},
            {"canonical_name": "React", "category": "Frontend Frameworks"},
            {"canonical_name": "Node.js", "category": "Backend Frameworks"},
            {"canonical_name": "SQL", "category": "Databases"},
            {"canonical_name": "Git", "category": "DevOps"}
        ],
        "experience": [
            {
                "company": "WebTech",
                "role": "Full-Stack Developer",
                "bullet_points": ["Developed React frontend and Node.js REST APIs connected to SQL."]
            }
        ],
        "projects": [
            {
                "title": "E-Commerce App",
                "technologies": ["React", "Node.js", "SQL"]
            }
        ],
        "education": [{"degree": "B.S. in Computer Science", "institution": "State University"}],
        "email": "dev@example.com",
        "phone": "555-0101",
        "linkedin_url": "https://linkedin.com/in/dev"
    }
    
    result = engine.evaluate(resume_data, role)
    assert "overall_score" in result
    assert 0.0 <= result["overall_score"] <= 100.0
    assert result["score_breakdown"]["skills"] > 70.0
    assert len(result["matched_skills"]) > 0
    assert "disclaimer" in result

def test_missing_skills_identification():
    engine = ATSScoringEngine()
    role = job_catalogue.get_role_by_id("ai-engineer")  # Requires PyTorch, Python, LLMs, Machine Learning
    
    resume_data = {
        "summary": "Junior web developer",
        "skills": [{"canonical_name": "HTML5"}, {"canonical_name": "CSS3"}],
        "experience": [],
        "projects": []
    }
    
    result = engine.evaluate(resume_data, role)
    missing = [m["skill"] for m in result["missing_skills"]]
    assert "Python" in missing
    assert "PyTorch" in missing
    assert result["overall_score"] < 50.0
