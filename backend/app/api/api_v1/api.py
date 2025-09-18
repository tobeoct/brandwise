from fastapi import APIRouter

from app.api.api_v1.endpoints import companies, content, analytics, auth

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(companies.router, prefix="/companies", tags=["companies"])
api_router.include_router(content.router, prefix="/companies", tags=["content"])
api_router.include_router(analytics.router, prefix="/companies", tags=["analytics"])