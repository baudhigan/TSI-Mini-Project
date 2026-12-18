from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from app.database import Base

IST = ZoneInfo("Asia/Kolkata")

class RequestHistory(Base):
    __tablename__ = "request_history"

    id = Column(Integer, primary_key=True, index=True)
    endpoint = Column(String(50), nullable=False)
    input_text = Column(Text, nullable=False)
    response = Column(Text, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(IST)
    )