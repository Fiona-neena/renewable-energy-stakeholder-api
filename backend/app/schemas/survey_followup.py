from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field

from backend.app.models.survey_followup import SurveyFollowUpStatus


class SurveyFollowUpBase(BaseModel):
    company_id: int
    survey_name: str = Field(min_length=2, max_length=255)
    status: SurveyFollowUpStatus = SurveyFollowUpStatus.not_started
    assigned_to: str | None = Field(default=None, max_length=255)
    due_date: date | None = None
    last_contacted_at: datetime | None = None
    next_follow_up_at: datetime | None = None
    response_received: bool = False
    response_received_at: datetime | None = None
    notes: str | None = None


class SurveyFollowUpCreate(SurveyFollowUpBase):
    pass


class SurveyFollowUpUpdate(BaseModel):
    company_id: int | None = None
    survey_name: str | None = Field(default=None, min_length=2, max_length=255)
    status: SurveyFollowUpStatus | None = None
    assigned_to: str | None = Field(default=None, max_length=255)
    due_date: date | None = None
    last_contacted_at: datetime | None = None
    next_follow_up_at: datetime | None = None
    response_received: bool | None = None
    response_received_at: datetime | None = None
    notes: str | None = None


class SurveyFollowUpRead(SurveyFollowUpBase):
    id: int
    created_by_user_id: int
    updated_by_user_id: int | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
