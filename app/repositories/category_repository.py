from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.models.category import Category
from app.schemas.category import CategoryCreate, CategoryUpdate

def get_all(db: Session, *, skip: int = 0, limit: int = 100) -> tuple[list[Category], int]:
    query = select(Category)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    items = db.scalars(query.order_by(Category.id_category).offset(skip).limit(limit)).all()
    return list(items), total

def get_by_id(db: Session, id_category) -> Category | None:
    return db.scalar(select(Category).where(Category.id_category == id_category))

def create(db: Session, data: CategoryCreate) -> Category:
    item = Category(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: Category, data: CategoryUpdate) -> Category:
    for key, value in data.model_dump().items():
        setattr(item, key, value)
    db.commit ()
    db.refresh(item)
    return item


def delete(db: Session, item: Category) -> None:
    db.delete(item)
    db.commit()