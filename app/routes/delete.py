from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import RequestHistory

router = APIRouter()

@router.delete("/delete")
def delete_record(id: int, db: Session = Depends(get_db)):
    history = db.query(RequestHistory).filter(
        RequestHistory.id == id
    ).first()

    if not history:
        raise HTTPException(
            status_code=404,
            detail="ID NOT FOUND"
        )
    
    try:
        db.delete(history)
        db.commit()

        return {
            "message": "HISTORY RECORD DELETED SUCCESSFULLY",
            "deleted_id": id
        }
    
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"UNABLE TO DELETE HISTORY: {str(e)}"
        )