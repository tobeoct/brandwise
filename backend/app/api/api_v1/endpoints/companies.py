from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas
from app.api import deps
from app.core.database import get_db
from app.models.user import User
from app.models.company import Company
from app.services.brand_service import BrandService

router = APIRouter()


@router.post("/", response_model=schemas.Company)
def create_company(
    *,
    db: Session = Depends(get_db),
    company_in: schemas.CompanyCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """Create new company"""
    company = Company(
        name=company_in.name,
        industry=company_in.industry,
        owner_id=current_user.id
    )
    db.add(company)
    db.commit()
    db.refresh(company)
    return company


@router.get("/{company_id}", response_model=schemas.Company)
def read_company(
    *,
    db: Session = Depends(get_db),
    company_id: int,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """Get company by ID"""
    company = db.query(Company).filter(
        Company.id == company_id,
        Company.owner_id == current_user.id
    ).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company


@router.post("/{company_id}/brand-onboarding")
async def complete_brand_onboarding(
    *,
    db: Session = Depends(get_db),
    company_id: int,
    brand_in: schemas.BrandProfileCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """Complete brand onboarding and create AI assistant"""
    brand_service = BrandService(db)
    return await brand_service.create_brand_profile(company_id, brand_in.dict(), current_user.id)


@router.get("/{company_id}/brand-profile")
def get_brand_profile(
    *,
    db: Session = Depends(get_db),
    company_id: int,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """Get brand profile"""
    brand_service = BrandService(db)
    return brand_service.get_brand_profile(company_id, current_user.id)


@router.put("/{company_id}/brand-profile")
async def update_brand_profile(
    *,
    db: Session = Depends(get_db),
    company_id: int,
    brand_update: schemas.BrandProfileCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """Update brand profile"""
    brand_service = BrandService(db)
    return await brand_service.update_brand_profile(company_id, brand_update.dict(), current_user.id)