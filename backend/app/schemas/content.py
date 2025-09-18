from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class ContentGoalRequest(BaseModel):
    content_goal: str
    target_platform: str = "general"
    content_type: str = "social_post"
    content_brief: str
    document_context: Optional[str] = None


class ContentGenerationRequest(BaseModel):
    content_id: int
    selected_style_index: int
    target_platforms: List[str]


class ContentRefinementRequest(BaseModel):
    platform: str
    feedback: str


class ContentBase(BaseModel):
    content_brief: str
    content_goal: str
    document_context: Optional[str] = None


class Content(ContentBase):
    id: int
    company_id: int
    recommended_styles: Optional[Dict[str, Any]] = None
    generated_content: Optional[Dict[str, Any]] = None
    final_selections: Optional[Dict[str, Any]] = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True