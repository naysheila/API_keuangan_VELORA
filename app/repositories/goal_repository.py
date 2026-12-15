from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.models.goal import Goal
from app.schemas.goal import GoalCreate, GoalUpdate


def get_all(db: Session, *, skip: int = 0, limit: int = 100) -> tuple[list[Goal], int]:
    query = select(Goal)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    items = db.scalars(query.order_by(Goal.id_goal).offset(skip).limit(limit)).all()
    return list(items), total


def get_by_id(db: Session, id_goal: int) -> Goal | None:
    return db.scalar(select(Goal).where(Goal.id_goal == id_goal))


def create(db: Session, data: GoalCreate) -> Goal:
    item = Goal(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: Goal, data: GoalUpdate) -> Goal:
    for key, value in data.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: Goal) -> None:
    db.delete(item)
    db.commit()