from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas
from app.api import deps
from app.core.database import get_db
from app.models.user import User
from app.services.content_service import ContentService

router = APIRouter()


@router.post("/{company_id}/content/analyze-goal")
async def analyze_content_goal(
    *,
    db: Session = Depends(get_db),
    company_id: int,
    goal_request: schemas.ContentGoalRequest,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """AI analyzes content goal and recommends optimal styles"""
    content_service = ContentService(db)
    return await content_service.analyze_content_goal(company_id, goal_request.dict(), current_user.id)


@router.post("/{company_id}/content/generate")
async def generate_content(
    *,
    db: Session = Depends(get_db),
    company_id: int,
    content_request: schemas.ContentGenerationRequest,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """Generate platform-optimized content using AI-recommended styles"""
    content_service = ContentService(db)
    return await content_service.generate_platform_content(company_id, content_request.dict(), current_user.id)


@router.post("/{company_id}/content/{content_id}/refine")
async def refine_content(
    *,
    db: Session = Depends(get_db),
    company_id: int,
    content_id: int,
    refinement_request: schemas.ContentRefinementRequest,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """Refine content based on user feedback"""
    content_service = ContentService(db)
    return await content_service.refine_content(content_id, refinement_request.dict(), current_user.id)


@router.get("/{company_id}/content", response_model=List[schemas.Content])
def get_content_history(
    *,
    db: Session = Depends(get_db),
    company_id: int,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """Get content generation history"""
    content_service = ContentService(db)
    return content_service.get_content_history(company_id, current_user.id)