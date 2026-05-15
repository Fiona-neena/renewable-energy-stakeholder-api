from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class CompanyBase(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    stakeholder_type: str = Field(min_length=2, max_length=100)
    sector: str = Field(min_length=2, max_length=100)
    contact_name: str = Field(min_length=2, max_length=255)
    contact_email: EmailStr
    contact_phone: str | None = Field(default=None, max_length=50)
    country: str = Field(min_length=2, max_length=100)
    notes: str | None = None
    is_active: bool = True


class CompanyCreate(CompanyBase):
    pass


class CompanyUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=255)
    stakeholder_type: str | None = Field(default=None, min_length=2, max_length=100)
    sector: str | None = Field(default=None, min_length=2, max_length=100)
    contact_name: str | None = Field(default=None, min_length=2, max_length=255)
    contact_email: EmailStr | None = None
    contact_phone: str | None = Field(default=None, max_length=50)
    country: str | None = Field(default=None, min_length=2, max_length=100)
    notes: str | None = None
    is_active: bool | None = None


class CompanyRead(CompanyBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
