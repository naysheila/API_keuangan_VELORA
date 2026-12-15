from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionUpdate


def get_all(db: Session, *, skip: int = 0, limit: int = 100) -> tuple[list[Transaction], int]:
    query = select(Transaction)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    items = db.scalars(query.order_by(Transaction.id_transaction).offset(skip).limit(limit)).all()
    return list(items), total


def get_by_id(db: Session, id_transaction: int) -> Transaction | None:
    return db.scalar(select(Transaction).where(Transaction.id_transaction == id_transaction))


def create(db: Session, data: TransactionCreate) -> Transaction:
    item = Transaction(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update(db: Session, item: Transaction, data: TransactionUpdate) -> Transaction:
    for key, value in data.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item: Transaction) -> None:
    db.delete(item)
    db.commit()