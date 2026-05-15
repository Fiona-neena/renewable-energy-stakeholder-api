from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Shared SQLAlchemy base class."""


from backend.app.models.company import Company  # noqa: E402,F401
from backend.app.models.survey_followup import SurveyFollowUp  # noqa: E402,F401
from backend.app.models.user import User  # noqa: E402,F401
