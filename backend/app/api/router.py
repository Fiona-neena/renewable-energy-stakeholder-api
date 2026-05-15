from fastapi import APIRouter

from backend.app.api.routes import auth, companies, survey_followups

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(companies.router)
api_router.include_router(survey_followups.router)