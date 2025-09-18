from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.core.database import Base


class Content(Base):
    __tablename__ = "contents"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"))
    content_brief = Column(Text, nullable=False)
    content_goal = Column(String(100))
    document_context = Column(Text)
    recommended_styles = Column(JSONB)  # AI style analysis results
    generated_content = Column(JSONB)   # Platform-optimized content for each platform
    final_selections = Column(JSONB)    # User's selected content per platform
    status = Column(String(50), default='draft')
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    company = relationship("Company", back_populates="contents")
    campaigns = relationship("Campaign", back_populates="content")