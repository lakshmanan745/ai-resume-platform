from fastapi import APIRouter
from app.job_description.analyzer import jd_analyzer
from app.schemas.resume_schemas import (
    JobDescriptionAnalyzeRequest,
    JobDescriptionRequirementsResponse
)

router = APIRouter(prefix="/job-descriptions", tags=["Job Description"])

@router.post("/analyze", response_model=JobDescriptionRequirementsResponse)
def analyze_job_description(payload: JobDescriptionAnalyzeRequest):
    """
    Analyzes pasted job description text to extract:
    - Required technical skills
    - Preferred / bonus skills
    - Experience years required
    - Core responsibilities
    - Key domain keywords
    """
    result = jd_analyzer.analyze(
        text=payload.job_description,
        job_title=payload.job_title,
        company_name=payload.company_name,
        experience_level=payload.experience_level
    )
    return result
