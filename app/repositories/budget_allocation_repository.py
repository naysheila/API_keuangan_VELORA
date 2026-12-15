from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.models.budget_allocation import BudgetAllocation
from app.schemas.budget_allocation import BudgetAllocationCreate, BudgetAllocationUpdate


def get_all(db: Session, *, skip: int = 0, limit: int = 100) -> tuple[list[BudgetAllocation], int]:
    query = select(BudgetAllocation)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    items = db.scalars(
        query.order_by(BudgetAllocation.id_allocation).offset(skip).limit(limit)
    ).all()
    return list(items), total


def get_by_id(db: Session, id_allocation: int) -> BudgetAllocation | None:
    return db.scalar(
        select(BudgetAllocation).where(BudgetAllocation.id_allocation == id_allocation)
    )


def create(db: Session, data: BudgetAllocationCreate) -> BudgetAllocation:
    item = BudgetAllocation(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: BudgetAllocation, data: BudgetAllocationUpdate) -> BudgetAllocation:
    for key, value in data.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: BudgetAllocation) -> None:
    db.delete(item)
    db.commit()