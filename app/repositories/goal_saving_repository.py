from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.models.goal_saving import GoalSaving
from app.schemas.goal_saving import GoalSavingCreate, GoalSavingUpdate


def get_all(db: Session, *, skip: int = 0, limit: int = 100) -> tuple[list[GoalSaving], int]:
    query = select(GoalSaving)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    items = db.scalars(query.order_by(GoalSaving.id_gs).offset(skip).limit(limit)).all()
    return list(items), total


def get_by_id(db: Session, id_gs: int) -> GoalSaving | None:
    return db.scalar(select(GoalSaving).where(GoalSaving.id_gs == id_gs))


def create(db: Session, data: GoalSavingCreate) -> GoalSaving:
    item = GoalSaving(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: GoalSaving, data: GoalSavingUpdate) -> GoalSaving:
    for key, value in data.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: GoalSaving) -> None:
    db.delete(item)
    db.commit()