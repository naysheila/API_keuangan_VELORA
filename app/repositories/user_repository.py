from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate

def get_all(db: Session, *, skip: int = 0, limit: int = 100) -> tuple[list[User], int]:
    query = select(User)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    items = db.scalars(query.order_by(User.id_user).offset(skip).limit(limit)).all()
    return list(items), total

def get_by_id(db: Session, id_user) -> User | None:
    return db.scalar(select(User).where(User.id_user == id_user))

def create(db: Session, data: UserCreate) -> User:
    item = User(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: User, data: UserUpdate) -> User:
    for key, value in data.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: User) -> None:
    db.delete(item)
    db.commit()