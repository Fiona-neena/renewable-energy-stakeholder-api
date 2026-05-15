from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from backend.app.models.company import Company
from backend.app.schemas.company import CompanyCreate, CompanyUpdate


def create_company(db: Session, payload: CompanyCreate) -> Company:
    existing = db.scalar(select(Company).where(Company.name == payload.name))
    if existing is not None:
        raise ValueError("A company with this name already exists")

    company = Company(**payload.model_dump())
    db.add(company)
    db.commit()
    db.refresh(company)
    return company


def list_companies(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    search: str | None = None,
    is_active: bool | None = None,
) -> list[Company]:
    query = select(Company)

    if search:
        term = f"%{search.strip()}%"
        query = query.where(
            or_(
                Company.name.ilike(term),
                Company.country.ilike(term),
                Company.sector.ilike(term),
                Company.stakeholder_type.ilike(term),
            )
        )

    if is_active is not None:
        query = query.where(Company.is_active == is_active)

    query = query.order_by(Company.name).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def get_company(db: Session, company_id: int) -> Company | None:
    return db.get(Company, company_id)


def update_company(db: Session, company: Company, payload: CompanyUpdate) -> Company:
    updates = payload.model_dump(exclude_unset=True)

    if "name" in updates and updates["name"] != company.name:
        existing = db.scalar(select(Company).where(Company.name == updates["name"]))
        if existing is not None:
            raise ValueError("A company with this name already exists")

    for field, value in updates.items():
        setattr(company, field, value)

    db.add(company)
    db.commit()
    db.refresh(company)
    return company


def delete_company(db: Session, company: Company) -> None:
    db.delete(company)
    db.commit()
