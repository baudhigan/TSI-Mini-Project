from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import RequestHistory
from app.schemas.request_models import SummariseRequest
from app.services.gemini_service import Summarise

router = APIRouter()

@router.post("/summarise")
def summarise_text(request: SummariseRequest, db: Session = Depends(get_db)):
    try:
          summary = Summarise(request.text)

          history = RequestHistory(
                endpoint="/summarise",
                input_text=request.text,
                response=summary
          )

          db.add(history)
          db.commit()
          db.refresh(history)

          return{
                "id": history.id,
                "text": request.text,
                "summary": summary,
                "message": "SUMMARY GENERATED AND SAVED SUCCESSFULLY!"
          }
    
    except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=500,
                detail = f"Unable to generate answers: {str(e)}"
            )