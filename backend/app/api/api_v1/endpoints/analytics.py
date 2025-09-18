from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api import deps
from app.core.database import get_db
from app.models.user import User

router = APIRouter()


@router.get("/{company_id}/analytics/dashboard")
def get_analytics_dashboard(
    *,
    db: Session = Depends(get_db),
    company_id: int,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """Get analytics dashboard data"""
    # TODO: Implement analytics
    return {"message": "Analytics dashboard coming soon"}