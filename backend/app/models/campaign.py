from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, ARRAY, DECIMAL, Text, Boolean
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.core.database import Base


class SocialAccount(Base):
    __tablename__ = "social_accounts"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"))
    platform = Column(String(20), nullable=False)  # 'twitter', 'linkedin', 'facebook'
    account_name = Column(String(255))
    access_token = Column(Text)
    refresh_token = Column(Text)
    token_expires_at = Column(DateTime(timezone=True))
    is_active = Column(Boolean, default=True)
    connected_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    company = relationship("Company", back_populates="social_accounts")


class Campaign(Base):
    __tablename__ = "campaigns"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"))
    content_id = Column(Integer, ForeignKey("contents.id"))
    campaign_name = Column(String(255))
    target_platforms = Column(ARRAY(Text))
    scheduled_date = Column(DateTime(timezone=True))
    status = Column(String(50), default='draft')  # 'draft', 'scheduled', 'published', 'failed'
    platform_results = Column(JSONB)  # Post IDs, URLs, success/failure per platform
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    published_at = Column(DateTime(timezone=True))

    # Relationships
    company = relationship("Company", back_populates="campaigns")
    content = relationship("Content", back_populates="campaigns")
    analytics = relationship("CampaignAnalytics", back_populates="campaign")


class CampaignAnalytics(Base):
    __tablename__ = "campaign_analytics"

    id = Column(Integer, primary_key=True, index=True)
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    total_impressions = Column(Integer, default=0)
    total_engagement = Column(Integer, default=0)
    total_clicks = Column(Integer, default=0)
    engagement_rate = Column(DECIMAL(5, 4))
    platform_breakdown = Column(JSONB)  # Metrics per platform
    ai_insights = Column(Text)
    collected_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    campaign = relationship("Campaign", back_populates="analytics")