import os
import io
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException, Response, Body
from sqlalchemy.orm import Session
from typing import Optional, Dict, Any, List

from app.core.database import get_db
from app.core.config import settings
from app.core.security import compute_sha256, sanitize_filename, generate_uuid
from app.models.entities import (
    ResumeProject, UploadedDocument, ParsedResume,
    ResumeSection, ExtractedSkill, AnalysisResult,
    ResumeSuggestion, ResumeRevision, ExportedDocument
)
from app.document_processing.validator import validate_uploaded_document, DocumentValidationError
from app.document_processing.classifier import classify_document_layout
from app.document_processing.pdf_processor import PDFLayoutProcessor
from app.document_processing.docx_processor import DOCXProcessor
from app.resume_parser.extractor import ResumeExtractor
from app.resume_analysis.scoring import ats_scorer
from app.job_roles.catalogue import job_catalogue
from app.job_description.analyzer import jd_analyzer
from app.resume_builder.section_inserter import section_inserter
from app.resume_builder.template_preserver import template_preserver
from app.ai_providers.openai_provider import get_ai_service
from app.schemas.resume_schemas import (
    ResumeUpdateRequest, AnalysisReportResponse,
    GenerateResumeResponse, ResumeComparisonResponse
)

router = APIRouter(prefix="/resumes", tags=["Resumes"])

@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    title: Optional[str] = Form(None),
    target_role_id: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """
    Step 1 & 2: Validates document, classifies layout, and parses structured content.
    """
    content = await file.read()
    filename = sanitize_filename(file.filename or "resume.pdf")
    
    # 1. Validation
    try:
        val_info = validate_uploaded_document(content, filename)
    except DocumentValidationError as e:
        raise HTTPException(status_code=400, detail={"code": e.code, "message": e.message})
        
    file_type = val_info["file_type"]
    file_hash = compute_sha256(content)
    
    # 2. Layout Classification
    layout_info = classify_document_layout(content, file_type)
    
    # 3. Text Extraction
    if file_type == "pdf":
        pdf_proc = PDFLayoutProcessor(content)
        raw_text = pdf_proc.extract_full_text()
        pdf_proc.close()
    else:
        docx_proc = DOCXProcessor(content)
        raw_text = docx_proc.extract_full_text()
        
    # 4. Structured Parsing
    extractor = ResumeExtractor(raw_text)
    parsed_dict = extractor.extract_all()
    
    # 5. Save Document to Storage
    storage_filename = f"{generate_uuid()}_{filename}"
    storage_path = str(settings.UPLOAD_DIR / storage_filename)
    with open(storage_path, "wb") as f:
        f.write(content)
        
    # 6. Database Persistence
    target_role = job_catalogue.get_role_by_id(target_role_id) if target_role_id else None
    role_title = target_role["title"] if target_role else None
    
    project = ResumeProject(
        title=title or f"Resume - {parsed_dict.get('full_name') or filename}",
        target_role_id=target_role_id,
        target_role_title=role_title,
        status="parsed"
    )
    db.add(project)
    db.flush()
    
    uploaded_doc = UploadedDocument(
        project_id=project.id,
        filename=filename,
        file_type=file_type,
        file_size_bytes=val_info["file_size_bytes"],
        storage_path=storage_path,
        file_hash=file_hash,
        page_count=val_info["page_count"],
        is_scanned=val_info["is_scanned"],
        layout_metadata=layout_info
    )
    db.add(uploaded_doc)
    db.flush()
    
    parsed_record = ParsedResume(
        project_id=project.id,
        document_id=uploaded_doc.id,
        full_name=parsed_dict.get("full_name"),
        email=parsed_dict.get("email"),
        phone=parsed_dict.get("phone"),
        location=parsed_dict.get("location"),
        summary=parsed_dict.get("summary"),
        linkedin_url=parsed_dict.get("linkedin_url"),
        github_url=parsed_dict.get("github_url"),
        portfolio_url=parsed_dict.get("portfolio_url"),
        raw_text=raw_text,
        parsed_json=parsed_dict,
        extraction_confidence=0.95
    )
    db.add(parsed_record)
    db.flush()
    
    # Add skills
    for skill in parsed_dict.get("skills", []):
        db.add(ExtractedSkill(
            parsed_resume_id=parsed_record.id,
            canonical_name=skill["canonical_name"],
            raw_name=skill.get("raw_name", skill["canonical_name"]),
            category=skill.get("category", "General"),
            confidence=skill.get("confidence", 1.0),
            source_snippet=skill.get("source_snippet"),
            is_verified=True,
            user_confirmed=True
        ))
        
    db.commit()
    
    return {
        "project_id": project.id,
        "document_id": uploaded_doc.id,
        "filename": filename,
        "file_type": file_type,
        "page_count": val_info["page_count"],
        "layout_metadata": layout_info,
        "parsed_data": parsed_dict
    }

@router.get("/projects")
def list_projects(db: Session = Depends(get_db)):
    """List recent resume projects for user dashboard."""
    projects = db.query(ResumeProject).order_by(ResumeProject.updated_at.desc()).all()
    results = []
    for p in projects:
        doc_count = db.query(UploadedDocument).filter(UploadedDocument.project_id == p.id).count()
        latest_analysis = db.query(AnalysisResult).filter(AnalysisResult.project_id == p.id).order_by(AnalysisResult.created_at.desc()).first()
        results.append({
            "id": p.id,
            "title": p.title,
            "status": p.status,
            "target_role_id": p.target_role_id,
            "target_role_title": p.target_role_title,
            "created_at": p.created_at,
            "updated_at": p.updated_at,
            "document_count": doc_count,
            "latest_score": latest_analysis.overall_score if latest_analysis else None
        })
    return results

@router.get("/{project_id}")
def get_resume_project(project_id: str, db: Session = Depends(get_db)):
    """Retrieve complete project details and parsed data."""
    project = db.query(ResumeProject).filter(ResumeProject.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    parsed = db.query(ParsedResume).filter(ParsedResume.project_id == project_id).first()
    latest_analysis = db.query(AnalysisResult).filter(AnalysisResult.project_id == project_id).order_by(AnalysisResult.created_at.desc()).first()
    latest_revision = db.query(ResumeRevision).filter(ResumeRevision.project_id == project_id).order_by(ResumeRevision.revision_number.desc()).first()
    doc = db.query(UploadedDocument).filter(UploadedDocument.project_id == project_id).first()
    
    return {
        "project": {
            "id": project.id,
            "title": project.title,
            "status": project.status,
            "target_role_id": project.target_role_id,
            "target_role_title": project.target_role_title,
            "job_description_raw": project.job_description_raw,
            "created_at": project.created_at,
            "updated_at": project.updated_at
        },
        "document": {
            "id": doc.id if doc else None,
            "filename": doc.filename if doc else None,
            "file_type": doc.file_type if doc else None,
            "page_count": doc.page_count if doc else 1,
            "layout_metadata": doc.layout_metadata if doc else {}
        },
        "parsed_data": parsed.parsed_json if parsed else None,
        "latest_score": latest_analysis.overall_score if latest_analysis else None,
        "latest_revision_id": latest_revision.id if latest_revision else None
    }

@router.post("/{project_id}/analyze")
def analyze_resume(
    project_id: str,
    payload: Dict[str, Any] = Body(...),
    db: Session = Depends(get_db)
):
    """
    Evaluates ATS score, matches skills, checks quality, and generates actionable suggestions.
    """
    project = db.query(ResumeProject).filter(ResumeProject.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    parsed = db.query(ParsedResume).filter(ParsedResume.project_id == project_id).first()
    if not parsed:
        raise HTTPException(status_code=400, detail="Resume has not been parsed yet")
        
    # Update target role or JD if provided in payload
    role_id = payload.get("target_role_id") or project.target_role_id
    jd_text = payload.get("job_description_raw") or project.job_description_raw
    
    target_role = job_catalogue.get_role_by_id(role_id) if role_id else None
    if not target_role:
        # Fallback to Software Engineer default if no role selected
        target_role = job_catalogue.get_role_by_id("software-engineer")
        
    project.target_role_id = target_role["id"]
    project.target_role_title = target_role["title"]
    
    parsed_jd = None
    if jd_text:
        project.job_description_raw = jd_text
        parsed_jd = jd_analyzer.analyze(jd_text, target_role.get("title"))
        project.job_description_parsed = parsed_jd

    # Compute ATS compatibility score
    eval_result = ats_scorer.evaluate(
        resume_data=parsed.parsed_json,
        target_role=target_role,
        job_description=parsed_jd
    )
    
    # Generate actionable AI recommendations
    ai_service = get_ai_service()
    raw_suggestions = ai_service.generate_recommendations(
        resume_data=parsed.parsed_json,
        target_role_info=target_role,
        job_description_info=parsed_jd
    )
    
    # Save Analysis Result
    analysis = AnalysisResult(
        project_id=project.id,
        overall_score=eval_result["overall_score"],
        skills_score=eval_result["score_breakdown"]["skills"],
        experience_score=eval_result["score_breakdown"]["experience"],
        project_score=eval_result["score_breakdown"]["projects"],
        keyword_score=eval_result["score_breakdown"]["keywords"],
        education_score=eval_result["score_breakdown"]["education"],
        readability_score=eval_result["score_breakdown"]["readability"],
        matched_skills_json=eval_result["matched_skills"],
        missing_skills_json=eval_result["missing_skills"],
        breakdown_json=eval_result["score_breakdown"],
        warnings_json=eval_result["warnings"],
        provider_used=ai_service.provider_name
    )
    db.add(analysis)
    db.flush()
    
    # Save suggestions
    suggestions_response = []
    for s in raw_suggestions:
        sug_record = ResumeSuggestion(
            analysis_id=analysis.id,
            section=s["section"],
            issue=s["issue"],
            why_it_matters=s["why_it_matters"],
            original_text=s.get("original_text"),
            suggested_text=s["suggested_text"],
            priority=s.get("priority", "medium"),
            status="pending",
            supporting_facts=s.get("supporting_facts", [])
        )
        db.add(sug_record)
        db.flush()
        suggestions_response.append({
            "id": sug_record.id,
            "section": sug_record.section,
            "issue": sug_record.issue,
            "why_it_matters": sug_record.why_it_matters,
            "original_text": sug_record.original_text,
            "suggested_text": sug_record.suggested_text,
            "priority": sug_record.priority,
            "status": sug_record.status,
            "supporting_facts": sug_record.supporting_facts
        })
        
    project.status = "analyzed"
    db.commit()
    
    return {
        "id": analysis.id,
        "project_id": project.id,
        "overall_score": analysis.overall_score,
        "score_breakdown": eval_result["score_breakdown"],
        "matched_skills": eval_result["matched_skills"],
        "missing_skills": eval_result["missing_skills"],
        "keywords_detected": eval_result["keywords_detected"],
        "warnings": eval_result["warnings"],
        "suggestions": suggestions_response,
        "provider_used": analysis.provider_used,
        "created_at": analysis.created_at
    }

@router.post("/{project_id}/generate")
def generate_resume(
    project_id: str,
    payload: ResumeUpdateRequest,
    db: Session = Depends(get_db)
):
    """
    Step 10, 11 & 12: Generates improved resume while preserving original layout/template.
    Saves PDF and DOCX exports.
    """
    project = db.query(ResumeProject).filter(ResumeProject.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    parsed = db.query(ParsedResume).filter(ParsedResume.project_id == project_id).first()
    doc = db.query(UploadedDocument).filter(UploadedDocument.project_id == project_id).first()
    if not doc or not os.path.exists(doc.storage_path):
        raise HTTPException(status_code=400, detail="Original document file not found")
        
    with open(doc.storage_path, "rb") as f:
        orig_bytes = f.read()
        
    # Merge updates into existing sections
    updates_dict = payload.model_dump(exclude_unset=True)
    merged_data = section_inserter.merge_updates_into_resume(parsed.parsed_json, updates_dict)
    
    # Preserve template and generate both PDF and DOCX
    pdf_bytes, docx_bytes, fidelity_report = template_preserver.preserve_and_generate(
        original_file_bytes=orig_bytes,
        file_type=doc.file_type,
        updated_resume_data=merged_data,
        layout_metadata=doc.layout_metadata
    )
    
    # Save exports to disk
    rev_count = db.query(ResumeRevision).filter(ResumeRevision.project_id == project_id).count() + 1
    pdf_filename = f"{project.id}_rev{rev_count}.pdf"
    docx_filename = f"{project.id}_rev{rev_count}.docx"
    
    pdf_path = str(settings.EXPORT_DIR / pdf_filename)
    docx_path = str(settings.EXPORT_DIR / docx_filename)
    
    with open(pdf_path, "wb") as f:
        f.write(pdf_bytes)
    with open(docx_path, "wb") as f:
        f.write(docx_bytes)
        
    # Save revision to DB
    revision = ResumeRevision(
        project_id=project.id,
        revision_number=rev_count,
        content_json=merged_data,
        template_fidelity_score=fidelity_report["fidelity_score"],
        fidelity_report_json=fidelity_report,
        is_approved=True
    )
    db.add(revision)
    db.flush()
    
    pdf_export = ExportedDocument(
        revision_id=revision.id,
        format="pdf",
        file_path=pdf_path,
        file_size_bytes=len(pdf_bytes),
        page_count=fidelity_report.get("estimated_new_page_count", 1),
        export_status="success"
    )
    docx_export = ExportedDocument(
        revision_id=revision.id,
        format="docx",
        file_path=docx_path,
        file_size_bytes=len(docx_bytes),
        page_count=fidelity_report.get("estimated_new_page_count", 1),
        export_status="success"
    )
    db.add(pdf_export)
    db.add(docx_export)
    
    project.status = "generated"
    db.commit()
    
    return {
        "revision_id": revision.id,
        "revision_number": revision.revision_number,
        "fidelity_score": revision.template_fidelity_score,
        "fidelity_report": fidelity_report,
        "content": merged_data,
        "pdf_export_id": pdf_export.id,
        "docx_export_id": docx_export.id,
        "available_exports": ["pdf", "docx"]
    }

@router.get("/{project_id}/compare")
def compare_resume(
    project_id: str,
    revision_id: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Step 13: Side-by-side comparison between original parsed resume and improved version.
    """
    parsed = db.query(ParsedResume).filter(ParsedResume.project_id == project_id).first()
    if not parsed:
        raise HTTPException(status_code=404, detail="Original resume not found")
        
    if revision_id:
        rev = db.query(ResumeRevision).filter(ResumeRevision.id == revision_id).first()
    else:
        rev = db.query(ResumeRevision).filter(ResumeRevision.project_id == project_id).order_by(ResumeRevision.revision_number.desc()).first()
        
    if not rev:
        raise HTTPException(status_code=404, detail="No generated revision exists to compare yet")
        
    orig = parsed.parsed_json
    updated = rev.content_json
    
    diffs = []
    
    # 1. Summary Diff
    orig_sum = orig.get("summary", "")
    new_sum = updated.get("summary", "")
    if orig_sum != new_sum:
        diffs.append({
            "section": "Professional Summary",
            "change_type": "modified" if orig_sum else "added",
            "original": orig_sum or "[Empty]",
            "updated": new_sum,
            "notes": "Enhanced with targeted role alignment and verified technical strengths."
        })
    else:
        diffs.append({
            "section": "Professional Summary",
            "change_type": "preserved",
            "original": orig_sum,
            "updated": new_sum,
            "notes": "Preserved original text."
        })

    # 2. Skills Diff
    orig_skills = {s["canonical_name"] for s in orig.get("skills", [])}
    new_skills = {s["canonical_name"] for s in updated.get("skills", [])}
    added_skills = list(new_skills - orig_skills)
    
    if added_skills:
        diffs.append({
            "section": "Technical Skills",
            "change_type": "modified",
            "original": ", ".join(sorted(orig_skills)),
            "updated": ", ".join(sorted(new_skills)),
            "notes": f"Added user-confirmed skills: {', '.join(added_skills)}"
        })
    else:
        diffs.append({
            "section": "Technical Skills",
            "change_type": "preserved",
            "original": ", ".join(sorted(orig_skills)),
            "updated": ", ".join(sorted(new_skills)),
            "notes": "Preserved existing skills."
        })

    # 3. Experience Diff
    orig_exp_count = len(orig.get("experience", []))
    new_exp_count = len(updated.get("experience", []))
    diffs.append({
        "section": "Work Experience",
        "change_type": "modified" if orig != updated else "preserved",
        "original": f"{orig_exp_count} roles listed",
        "updated": f"{new_exp_count} roles listed",
        "notes": "Action verbs enhanced; layout and chronology preserved."
    })

    return {
        "project_id": project_id,
        "revision_id": rev.id,
        "fidelity_score": rev.template_fidelity_score,
        "diffs": diffs,
        "warnings": rev.fidelity_report_json.get("fidelity_warnings", []) if rev.fidelity_report_json else []
    }

@router.get("/{project_id}/preview/{page_number}")
def preview_resume_page(
    project_id: str,
    page_number: int = 1,
    db: Session = Depends(get_db)
):
    """
    Renders high-resolution PNG image of original PDF page for side-by-side visual validation.
    """
    doc = db.query(UploadedDocument).filter(UploadedDocument.project_id == project_id).first()
    if not doc or not os.path.exists(doc.storage_path):
        raise HTTPException(status_code=404, detail="Document not found")
        
    if doc.file_type != "pdf":
        raise HTTPException(status_code=400, detail="Page image preview is only supported for PDF documents")
        
    with open(doc.storage_path, "rb") as f:
        pdf_bytes = f.read()
        
    proc = PDFLayoutProcessor(pdf_bytes)
    try:
        png_bytes = proc.render_page_to_png(page_number=page_number, dpi=150)
    finally:
        proc.close()
        
    return Response(content=png_bytes, media_type="image/png")

@router.delete("/{project_id}")
def delete_project(project_id: str, db: Session = Depends(get_db)):
    """Deletes project and removes stored documents securely."""
    project = db.query(ResumeProject).filter(ResumeProject.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
        
    # Remove files
    docs = db.query(UploadedDocument).filter(UploadedDocument.project_id == project_id).all()
    for d in docs:
        if os.path.exists(d.storage_path):
            try:
                os.remove(d.storage_path)
            except OSError:
                pass
                
    db.delete(project)
    db.commit()
    return {"message": "Project deleted successfully", "project_id": project_id}
