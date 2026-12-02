import io
from fastapi.testclient import TestClient

def test_health_endpoint(client: TestClient):
    res = client.get("/health")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"

def test_job_roles_list_and_search(client: TestClient):
    res = client.get("/api/v1/job-roles?search=python")
    assert res.status_code == 200
    roles = res.json()
    assert len(roles) >= 1
    assert any("python" in r["title"].lower() for r in roles)

def test_job_description_analyze_endpoint(client: TestClient):
    jd_payload = {
        "job_title": "Backend Engineer",
        "job_description": "We are looking for a Senior Backend Engineer. Requirements: Must have 4+ years of Python and FastAPI. Experience with Docker and PostgreSQL is essential. Nice to have: Kubernetes and AWS experience."
    }
    res = client.post("/api/v1/job-descriptions/analyze", json=jd_payload)
    assert res.status_code == 200
    data = res.json()
    assert "Python" in data["required_skills"]
    assert "FastAPI" in data["required_skills"]
    assert "Kubernetes" in data["preferred_skills"] or "AWS" in data["preferred_skills"]

def test_full_resume_workflow_e2e(client: TestClient, sample_pdf_bytes):
    # 1. Upload Resume
    files = {"file": ("my_resume.pdf", sample_pdf_bytes, "application/pdf")}
    data = {"title": "Jane Doe Test Project", "target_role_id": "fullstack-developer"}
    upload_res = client.post("/api/v1/resumes/upload", files=files, data=data)
    assert upload_res.status_code == 200
    upload_data = upload_res.json()
    project_id = upload_data["project_id"]
    assert project_id is not None
    assert upload_data["parsed_data"]["full_name"] == "Jane Doe"
    assert len(upload_data["parsed_data"]["skills"]) > 0

    # 2. Get Project Details
    proj_res = client.get(f"/api/v1/resumes/{project_id}")
    assert proj_res.status_code == 200
    assert proj_res.json()["project"]["title"] == "Jane Doe Test Project"

    # 3. Analyze Resume
    analyze_payload = {
        "target_role_id": "fullstack-developer",
        "job_description_raw": "Seeking Full-Stack Developer with React, TypeScript, Python, and Docker."
    }
    analyze_res = client.post(f"/api/v1/resumes/{project_id}/analyze", json=analyze_payload)
    assert analyze_res.status_code == 200
    analysis_data = analyze_res.json()
    assert analysis_data["overall_score"] > 60.0
    assert len(analysis_data["matched_skills"]) > 0
    assert len(analysis_data["suggestions"]) > 0
    
    suggestion_id = analysis_data["suggestions"][0]["id"]

    # 4. Accept a Suggestion
    accept_res = client.post(f"/api/v1/suggestions/{suggestion_id}/accept")
    assert accept_res.status_code == 200
    assert accept_res.json()["status"] == "accepted"

    # 5. Generate Improved Resume with Layout Preservation
    generate_payload = {
        "summary": "Accomplished Full-Stack Engineer with proven excellence in Python, React, and cloud architectures.",
        "skills": upload_data["parsed_data"]["skills"] + [{"canonical_name": "Kubernetes", "category": "DevOps"}]
    }
    gen_res = client.post(f"/api/v1/resumes/{project_id}/generate", json=generate_payload)
    assert gen_res.status_code == 200
    gen_data = gen_res.json()
    assert gen_data["fidelity_score"] >= 80.0
    pdf_export_id = gen_data["pdf_export_id"]
    docx_export_id = gen_data["docx_export_id"]

    # 6. Compare Original vs Improved
    compare_res = client.get(f"/api/v1/resumes/{project_id}/compare")
    assert compare_res.status_code == 200
    comp_data = compare_res.json()
    assert len(comp_data["diffs"]) > 0
    assert comp_data["fidelity_score"] >= 80.0

    # 7. Download PDF Export
    dl_pdf = client.get(f"/api/v1/exports/{pdf_export_id}/download")
    assert dl_pdf.status_code == 200
    assert dl_pdf.headers["content-type"] == "application/pdf"
    assert len(dl_pdf.content) > 500

    # 8. Download DOCX Export
    dl_docx = client.get(f"/api/v1/exports/{docx_export_id}/download")
    assert dl_docx.status_code == 200
    assert len(dl_docx.content) > 500

    # 9. Preview Page Image
    prev_res = client.get(f"/api/v1/resumes/{project_id}/preview/1")
    assert prev_res.status_code == 200
    assert prev_res.headers["content-type"] == "image/png"
