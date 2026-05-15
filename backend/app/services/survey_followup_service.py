from datetime import date, datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models.company import Company
from backend.app.models.survey_followup import SurveyFollowUp, SurveyFollowUpStatus
from backend.app.schemas.survey_followup import SurveyFollowUpCreate, SurveyFollowUpUpdate


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _ensure_company_exists(db: Session, company_id: int) -> None:
    company = db.get(Company, company_id)
    if company is None:
        raise ValueError("Company does not exist")


def _set_response_timestamp(payload: dict) -> None:
    if payload.get("response_received") and not payload.get("response_received_at"):
        payload["response_received_at"] = _utc_now()
    if payload.get("response_received") is False and "response_received_at" not in payload:
        payload["response_received_at"] = None


def create_followup(db: Session, payload: SurveyFollowUpCreate, user_id: int) -> SurveyFollowUp:
    data = payload.model_dump()
    _ensure_company_exists(db, data["company_id"])
    _set_response_timestamp(data)
    followup = SurveyFollowUp(
        **data,
        created_by_user_id=user_id,
        updated_by_user_id=user_id,
    )
    db.add(followup)
    db.commit()
    db.refresh(followup)
    return followup


def list_followups(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    company_id: int | None = None,
    status_filter: SurveyFollowUpStatus | None = None,
    overdue_only: bool = False,
) -> list[SurveyFollowUp]:
    query = select(SurveyFollowUp)

    if company_id is not None:
        query = query.where(SurveyFollowUp.company_id == company_id)

    if status_filter is not None:
        query = query.where(SurveyFollowUp.status == status_filter)

    if overdue_only:
        query = query.where(
            SurveyFollowUp.due_date.is_not(None),
            SurveyFollowUp.due_date < date.today(),
            ~SurveyFollowUp.status.in_([SurveyFollowUpStatus.completed, SurveyFollowUpStatus.closed]),
        )

    query = query.order_by(SurveyFollowUp.due_date, SurveyFollowUp.id).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def get_followup(db: Session, followup_id: int) -> SurveyFollowUp | None:
    return db.get(SurveyFollowUp, followup_id)


def update_followup(
    db: Session,
    followup: SurveyFollowUp,
    payload: SurveyFollowUpUpdate,
    user_id: int,
) -> SurveyFollowUp:
    updates = payload.model_dump(exclude_unset=True)

    if "company_id" in updates:
        _ensure_company_exists(db, updates["company_id"])

    _set_response_timestamp(updates)

    for field, value in updates.items():
        setattr(followup, field, value)

    followup.updated_by_user_id = user_id
    db.add(followup)
    db.commit()
    db.refresh(followup)
    return followup


def delete_followup(db: Session, followup: SurveyFollowUp) -> None:
    db.delete(followup)
    db.commit()
