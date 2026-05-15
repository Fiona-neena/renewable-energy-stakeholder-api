from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from backend.app.api.deps import get_current_active_user
from backend.app.db.session import get_db
from backend.app.models.survey_followup import SurveyFollowUpStatus
from backend.app.models.user import User
from backend.app.schemas.survey_followup import (
    SurveyFollowUpCreate,
    SurveyFollowUpRead,
    SurveyFollowUpUpdate,
)
from backend.app.services import survey_followup_service


router = APIRouter(prefix="/survey-followups", tags=["Survey Follow-Ups"])


@router.post("/", response_model=SurveyFollowUpRead, status_code=status.HTTP_201_CREATED)
def create_followup(
    payload: SurveyFollowUpCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
) -> SurveyFollowUpRead:
    try:
        return survey_followup_service.create_followup(db, payload, current_user.id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.get("/", response_model=list[SurveyFollowUpRead])
def list_followups(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=200),
    company_id: int | None = Query(default=None),
    status_filter: SurveyFollowUpStatus | None = Query(default=None, alias="status"),
    overdue_only: bool = Query(default=False),
) -> list[SurveyFollowUpRead]:
    del current_user
    return survey_followup_service.list_followups(
        db=db,
        skip=skip,
        limit=limit,
        company_id=company_id,
        status_filter=status_filter,
        overdue_only=overdue_only,
    )


@router.get("/{followup_id}", response_model=SurveyFollowUpRead)
def get_followup(
    followup_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
) -> SurveyFollowUpRead:
    del current_user
    followup = survey_followup_service.get_followup(db, followup_id)
    if followup is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Survey follow-up not found",
        )
    return followup


@router.put("/{followup_id}", response_model=SurveyFollowUpRead)
def update_followup(
    followup_id: int,
    payload: SurveyFollowUpUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
) -> SurveyFollowUpRead:
    followup = survey_followup_service.get_followup(db, followup_id)
    if followup is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Survey follow-up not found",
        )

    try:
        return survey_followup_service.update_followup(db, followup, payload, current_user.id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.delete("/{followup_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_followup(
    followup_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
) -> None:
    del current_user
    followup = survey_followup_service.get_followup(db, followup_id)
    if followup is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Survey follow-up not found",
        )
    survey_followup_service.delete_followup(db, followup)
