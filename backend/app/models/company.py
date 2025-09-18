from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.core.database import Base


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    industry = Column(String(100))
    owner_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    owner = relationship("User", back_populates="companies")
    brand_profile = relationship("BrandProfile", back_populates="company", uselist=False)
    social_accounts = relationship("SocialAccount", back_populates="company")
    contents = relationship("Content", back_populates="company")
    campaigns = relationship("Campaign", back_populates="company")