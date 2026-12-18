from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import RequestHistory
from app.schemas.request_models import AskRequest
from app.services.gemini_service import Ask

router = APIRouter()

@router.post("/ask")
def ask_question(request: AskRequest, db: Session = Depends(get_db)):
    try:
        answer = Ask(request.prompt)

        history = RequestHistory(
            endpoint="/ask",
            input_text=request.prompt,
            response=answer
        )

        db.add(history)
        db.commit()
        db.refresh(history)

        return{
            "id": history.id,
            "question": request.prompt,
            "answer": answer,
            "message": "ANSWER GENERATED AND SAVED SUCCESSFULLY!"
        }

    except Exception as e:
        db.rollback()                       
        raise HTTPException(
            status_code = 500,
            detail = f"Unable to generate answers: {str(e)}"
        )