import datetime
from sqlalchemy import (
    Column, String, Integer, Float, Boolean, Text, DateTime, ForeignKey, JSON
)
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.core.security import generate_uuid

class User(Base):
    __tablename__ = "users"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    projects = relationship("ResumeProject", back_populates="user", cascade="all, delete-orphan")

class ResumeProject(Base):
    __tablename__ = "resume_projects"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=True)
    title = Column(String(255), nullable=False, default="Untitled Resume Project")
    target_role_id = Column(String(100), nullable=True)
    target_role_title = Column(String(255), nullable=True)
    job_description_raw = Column(Text, nullable=True)
    job_description_parsed = Column(JSON, nullable=True)
    status = Column(String(50), default="draft")  # draft, uploaded, parsed, analyzed, generated, completed
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    
    user = relationship("User", back_populates="projects")
    documents = relationship("UploadedDocument", back_populates="project", cascade="all, delete-orphan")
    parsed_resumes = relationship("ParsedResume", back_populates="project", cascade="all, delete-orphan")
    analyses = relationship("AnalysisResult", back_populates="project", cascade="all, delete-orphan")
    revisions = relationship("ResumeRevision", back_populates="project", cascade="all, delete-orphan")

class UploadedDocument(Base):
    __tablename__ = "uploaded_documents"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    project_id = Column(String(36), ForeignKey("resume_projects.id"), nullable=False)
    filename = Column(String(255), nullable=False)
    file_type = Column(String(20), nullable=False)  # pdf, docx
    file_size_bytes = Column(Integer, nullable=False)
    storage_path = Column(String(512), nullable=False)
    file_hash = Column(String(64), nullable=False)
    page_count = Column(Integer, default=1)
    is_scanned = Column(Boolean, default=False)
    layout_metadata = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    project = relationship("ResumeProject", back_populates="documents")
    parsed_resume = relationship("ParsedResume", back_populates="document", uselist=False, cascade="all, delete-orphan")

class ParsedResume(Base):
    __tablename__ = "parsed_resumes"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    project_id = Column(String(36), ForeignKey("resume_projects.id"), nullable=False)
    document_id = Column(String(36), ForeignKey("uploaded_documents.id"), nullable=False)
    full_name = Column(String(255), nullable=True)
    email = Column(String(255), nullable=True)
    phone = Column(String(50), nullable=True)
    location = Column(String(255), nullable=True)
    summary = Column(Text, nullable=True)
    linkedin_url = Column(String(255), nullable=True)
    github_url = Column(String(255), nullable=True)
    portfolio_url = Column(String(255), nullable=True)
    raw_text = Column(Text, nullable=False)
    parsed_json = Column(JSON, nullable=False)  # Complete structured representation
    extraction_confidence = Column(Float, default=1.0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    project = relationship("ResumeProject", back_populates="parsed_resumes")
    document = relationship("UploadedDocument", back_populates="parsed_resume")
    sections = relationship("ResumeSection", back_populates="parsed_resume", cascade="all, delete-orphan")
    skills = relationship("ExtractedSkill", back_populates="parsed_resume", cascade="all, delete-orphan")

class ResumeSection(Base):
    __tablename__ = "resume_sections"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    parsed_resume_id = Column(String(36), ForeignKey("parsed_resumes.id"), nullable=False)
    section_type = Column(String(50), nullable=False)  # summary, skills, experience, education, projects, certifications, etc.
    title = Column(String(100), nullable=False)
    raw_content = Column(Text, nullable=True)
    items_json = Column(JSON, nullable=True)
    original_order = Column(Integer, default=0)
    
    parsed_resume = relationship("ParsedResume", back_populates="sections")

class ExtractedSkill(Base):
    __tablename__ = "extracted_skills"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    parsed_resume_id = Column(String(36), ForeignKey("parsed_resumes.id"), nullable=False)
    canonical_name = Column(String(100), nullable=False, index=True)
    raw_name = Column(String(100), nullable=False)
    category = Column(String(100), nullable=False)
    confidence = Column(Float, default=1.0)
    source_snippet = Column(String(255), nullable=True)
    is_verified = Column(Boolean, default=True)
    user_confirmed = Column(Boolean, default=True)
    
    parsed_resume = relationship("ParsedResume", back_populates="skills")

class AnalysisResult(Base):
    __tablename__ = "analysis_results"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    project_id = Column(String(36), ForeignKey("resume_projects.id"), nullable=False)
    overall_score = Column(Float, nullable=False)  # 0 to 100
    skills_score = Column(Float, nullable=False)
    experience_score = Column(Float, nullable=False)
    project_score = Column(Float, nullable=False)
    keyword_score = Column(Float, nullable=False)
    education_score = Column(Float, nullable=False)
    readability_score = Column(Float, nullable=False)
    
    matched_skills_json = Column(JSON, nullable=False)
    missing_skills_json = Column(JSON, nullable=False)
    breakdown_json = Column(JSON, nullable=False)
    warnings_json = Column(JSON, nullable=False)
    provider_used = Column(String(50), nullable=False)  # "openai", "rule_based_fallback"
    rule_version = Column(String(20), default="1.0.0")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    project = relationship("ResumeProject", back_populates="analyses")
    suggestions = relationship("ResumeSuggestion", back_populates="analysis", cascade="all, delete-orphan")

class ResumeSuggestion(Base):
    __tablename__ = "resume_suggestions"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    analysis_id = Column(String(36), ForeignKey("analysis_results.id"), nullable=False)
    section = Column(String(50), nullable=False)
    issue = Column(String(255), nullable=False)
    why_it_matters = Column(Text, nullable=False)
    original_text = Column(Text, nullable=True)
    suggested_text = Column(Text, nullable=False)
    priority = Column(String(20), default="medium")  # high, medium, low
    status = Column(String(20), default="pending")  # pending, accepted, rejected
    supporting_facts = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    analysis = relationship("AnalysisResult", back_populates="suggestions")

class ResumeRevision(Base):
    __tablename__ = "resume_revisions"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    project_id = Column(String(36), ForeignKey("resume_projects.id"), nullable=False)
    revision_number = Column(Integer, default=1)
    content_json = Column(JSON, nullable=False)  # Updated resume data model
    template_fidelity_score = Column(Float, nullable=True)  # 0 to 100
    fidelity_report_json = Column(JSON, nullable=True)
    is_approved = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    project = relationship("ResumeProject", back_populates="revisions")
    exports = relationship("ExportedDocument", back_populates="revision", cascade="all, delete-orphan")

class ExportedDocument(Base):
    __tablename__ = "exported_documents"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    revision_id = Column(String(36), ForeignKey("resume_revisions.id"), nullable=False)
    format = Column(String(10), nullable=False)  # pdf, docx
    file_path = Column(String(512), nullable=False)
    file_size_bytes = Column(Integer, nullable=False)
    page_count = Column(Integer, default=1)
    export_status = Column(String(20), default="success")
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    revision = relationship("ResumeRevision", back_populates="exports")
