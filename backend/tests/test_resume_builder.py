import fitz
from app.resume_builder.section_inserter import section_inserter
from app.resume_builder.template_preserver import template_preserver

def test_section_inserter_skill_merging():
    original = {
        "full_name": "Alice Bob",
        "skills": [{"canonical_name": "Python", "category": "Programming Languages"}],
        "experience": [{"company": "Alpha Corp", "role": "Dev"}],
        "projects": []
    }
    
    updates = {
        "skills": [
            {"canonical_name": "Docker", "category": "DevOps"},
            {"canonical_name": "Python", "category": "Programming Languages"}  # Duplicate
        ]
    }
    
    merged = section_inserter.merge_updates_into_resume(original, updates)
    skill_names = [s["canonical_name"] for s in merged["skills"]]
    assert len(skill_names) == 2
    assert "Python" in skill_names
    assert "Docker" in skill_names
    # Unaffected sections preserved
    assert merged["experience"][0]["company"] == "Alpha Corp"

def test_template_preserver_pdf_export(sample_pdf_bytes):
    updated_data = {
        "full_name": "Jane Doe",
        "email": "jane.doe@example.com",
        "phone": "(555) 123-4567",
        "summary": "Updated senior engineer with deep cloud expertise.",
        "skills": [
            {"canonical_name": "Python", "category": "Languages"},
            {"canonical_name": "Kubernetes", "category": "DevOps"}
        ],
        "experience": [
            {"company": "TechCorp", "role": "Lead Architect", "bullet_points": ["Engineered distributed services."]}
        ]
    }
    
    pdf_bytes, docx_bytes, fidelity_report = template_preserver.preserve_and_generate(
        sample_pdf_bytes,
        "pdf",
        updated_data
    )
    
    assert len(pdf_bytes) > 500
    assert len(docx_bytes) > 500
    assert fidelity_report["fidelity_score"] >= 80.0
    
    # Verify PDF text is selectable
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    text = doc[0].get_text()
    assert "Jane Doe" in text
    assert "Kubernetes" in text
    doc.close()
