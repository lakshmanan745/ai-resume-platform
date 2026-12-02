from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.entities import ResumeSuggestion

router = APIRouter(prefix="/suggestions", tags=["Suggestions"])

@router.post("/{suggestion_id}/accept")
def accept_suggestion(suggestion_id: str, db: Session = Depends(get_db)):
    """Mark an AI recommendation as accepted by the user."""
    sug = db.query(ResumeSuggestion).filter(ResumeSuggestion.id == suggestion_id).first()
    if not sug:
        raise HTTPException(status_code=404, detail="Suggestion not found")
    sug.status = "accepted"
    db.commit()
    return {"message": "Suggestion accepted", "id": suggestion_id, "status": "accepted"}

@router.post("/{suggestion_id}/reject")
def reject_suggestion(suggestion_id: str, db: Session = Depends(get_db)):
    """Mark an AI recommendation as rejected by the user."""
    sug = db.query(ResumeSuggestion).filter(ResumeSuggestion.id == suggestion_id).first()
    if not sug:
        raise HTTPException(status_code=404, detail="Suggestion not found")
    sug.status = "rejected"
    db.commit()
    return {"message": "Suggestion rejected", "id": suggestion_id, "status": "rejected"}
