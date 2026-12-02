from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

class SkillSchema(BaseModel):
    canonical_name: str
    category: str = "General"
    confidence: float = 1.0
    is_verified: bool = True
    user_confirmed: bool = True
    source_snippet: Optional[str] = None

class ExperienceItemSchema(BaseModel):
    company: str
    role: str
    location: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    is_current: bool = False
    bullet_points: List[str] = []

class EducationItemSchema(BaseModel):
    institution: str
    degree: str
    field_of_study: Optional[str] = None
    graduation_year: Optional[str] = None
    gpa: Optional[str] = None

class ProjectItemSchema(BaseModel):
    title: str
    description: Optional[str] = None
    technologies: List[str] = []
    link: Optional[str] = None
    bullet_points: List[str] = []

class CertificationItemSchema(BaseModel):
    name: str
    issuer: Optional[str] = None
    issue_date: Optional[str] = None
    credential_id: Optional[str] = None

class ParsedResumeData(BaseModel):
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    summary: Optional[str] = None
    linkedin_url: Optional[str] = None
    github_url: Optional[str] = None
    portfolio_url: Optional[str] = None
    skills: List[SkillSchema] = []
    experience: List[ExperienceItemSchema] = []
    education: List[EducationItemSchema] = []
    projects: List[ProjectItemSchema] = []
    certifications: List[CertificationItemSchema] = []
    raw_sections: Dict[str, str] = {}

class ProjectCreateRequest(BaseModel):
    title: Optional[str] = "My Resume Project"
    target_role_id: Optional[str] = None
    target_role_title: Optional[str] = None

class ProjectResponse(BaseModel):
    id: str
    title: str
    status: str
    target_role_id: Optional[str] = None
    target_role_title: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    document_count: int = 0
    latest_score: Optional[float] = None

    class Config:
        from_attributes = True

class JobRoleResponse(BaseModel):
    id: str
    title: str
    category: str
    description: str
    experience_levels: List[str]
    required_skills: List[str]
    preferred_skills: List[str]
    responsibilities: List[str]
    related_roles: List[str]
    suggested_learning: List[str]

class JobDescriptionAnalyzeRequest(BaseModel):
    job_description: str = Field(..., min_length=20)
    job_title: Optional[str] = None
    company_name: Optional[str] = None
    experience_level: Optional[str] = None

class JobDescriptionRequirementsResponse(BaseModel):
    job_title: Optional[str] = None
    company_name: Optional[str] = None
    required_skills: List[str] = []
    preferred_skills: List[str] = []
    responsibilities: List[str] = []
    extracted_keywords: List[str] = []
    experience_years_detected: Optional[str] = None

class SuggestionResponse(BaseModel):
    id: str
    section: str
    issue: str
    why_it_matters: str
    original_text: Optional[str] = None
    suggested_text: str
    priority: str
    status: str
    supporting_facts: Optional[List[str]] = None

class AnalysisScoreBreakdown(BaseModel):
    skills: float
    experience: float
    projects: float
    keywords: float
    education: float
    readability: float

class AnalysisReportResponse(BaseModel):
    id: str
    project_id: str
    overall_score: float
    score_breakdown: AnalysisScoreBreakdown
    matched_skills: List[Dict[str, Any]]
    missing_skills: List[Dict[str, Any]]
    keywords_detected: List[str]
    warnings: List[Dict[str, Any]]
    suggestions: List[SuggestionResponse]
    provider_used: str
    created_at: datetime

class ResumeUpdateRequest(BaseModel):
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    summary: Optional[str] = None
    linkedin_url: Optional[str] = None
    github_url: Optional[str] = None
    portfolio_url: Optional[str] = None
    skills: Optional[List[SkillSchema]] = None
    experience: Optional[List[ExperienceItemSchema]] = None
    education: Optional[List[EducationItemSchema]] = None
    projects: Optional[List[ProjectItemSchema]] = None
    certifications: Optional[List[CertificationItemSchema]] = None

class FidelityMetric(BaseModel):
    name: str
    score: float
    status: str  # "preserved", "minor_change", "adjusted"
    details: str

class TemplateFidelityReport(BaseModel):
    fidelity_score: float  # 0 to 100
    metrics: List[FidelityMetric]
    original_page_count: int
    estimated_new_page_count: int
    fidelity_warnings: List[str] = []
    in_place_editing_supported: bool

class GenerateResumeResponse(BaseModel):
    revision_id: str
    revision_number: int
    fidelity_score: float
    fidelity_report: TemplateFidelityReport
    content: ParsedResumeData
    available_exports: List[str]  # ["pdf", "docx"]

class ComparisonDiffItem(BaseModel):
    section: str
    change_type: str  # "added", "removed", "modified", "preserved"
    original: Optional[str] = None
    updated: Optional[str] = None
    notes: Optional[str] = None

class ResumeComparisonResponse(BaseModel):
    project_id: str
    revision_id: str
    fidelity_score: float
    diffs: List[ComparisonDiffItem]
    warnings: List[str]
