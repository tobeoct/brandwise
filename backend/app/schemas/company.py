from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class CompanyBase(BaseModel):
    name: str
    industry: Optional[str] = None


class CompanyCreate(CompanyBase):
    pass


class Company(CompanyBase):
    id: int
    owner_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class BrandProfileBase(BaseModel):
    target_audience: str
    brand_voice: str
    core_messages: List[str]
    communication_guidelines: str
    content_goals: List[str]


class BrandProfileCreate(BrandProfileBase):
    pass


class BrandProfile(BrandProfileBase):
    id: int
    company_id: int
    assistant_id: Optional[str] = None
    system_prompt: str
    created_at: datetime

    class Config:
        from_attributes = True