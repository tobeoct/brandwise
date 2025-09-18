from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, ARRAY
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.core.database import Base


class BrandProfile(Base):
    __tablename__ = "brand_profiles"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"))
    target_audience = Column(Text)
    brand_voice = Column(String(50))
    core_messages = Column(ARRAY(Text))
    communication_guidelines = Column(Text)
    content_goals = Column(ARRAY(Text))
    assistant_id = Column(String(255), unique=True)
    system_prompt = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    company = relationship("Company", back_populates="brand_profile")