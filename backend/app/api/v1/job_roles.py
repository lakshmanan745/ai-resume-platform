from fastapi import APIRouter, Query, HTTPException
from typing import List, Optional
from app.job_roles.catalogue import job_catalogue
from app.schemas.resume_schemas import JobRoleResponse

router = APIRouter(prefix="/job-roles", tags=["Job Roles"])

@router.get("", response_model=List[JobRoleResponse])
def list_job_roles(
    category: Optional[str] = Query(None, description="Filter by role category"),
    search: Optional[str] = Query(None, description="Search query")
):
    """Retrieve searchable IT job roles catalogue."""
    return job_catalogue.get_all_roles(category=category, search=search)

@router.get("/categories", response_model=List[str])
def list_categories():
    """List all available IT job role categories."""
    return job_catalogue.get_categories()

@router.get("/{role_id}", response_model=JobRoleResponse)
def get_job_role(role_id: str):
    """Retrieve details for a specific IT role."""
    role = job_catalogue.get_role_by_id(role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Job role not found")
    return role
