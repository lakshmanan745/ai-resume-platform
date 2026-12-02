import os
from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.entities import ExportedDocument

router = APIRouter(prefix="/exports", tags=["Exports"])

@router.get("/{export_id}/download")
def download_export(export_id: str, db: Session = Depends(get_db)):
    """Securely downloads generated PDF or DOCX file."""
    doc = db.query(ExportedDocument).filter(ExportedDocument.id == export_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Exported document not found")
        
    if not os.path.exists(doc.file_path):
        raise HTTPException(status_code=404, detail="Document file missing from storage")
        
    media_type = "application/pdf" if doc.format == "pdf" else "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    filename = f"improved_resume.{doc.format}"
    
    return FileResponse(
        path=doc.file_path,
        media_type=media_type,
        filename=filename,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'}
    )
