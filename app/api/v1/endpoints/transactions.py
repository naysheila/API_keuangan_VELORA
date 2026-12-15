from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import transaction_repository as repo
from app.schemas.transaction import (
    TransactionCreate,
    TransactionListResponse,
    TransactionResponse,
    TransactionUpdate,
)

router = APIRouter()


@router.get("/", response_model=TransactionListResponse)
def list_transactions(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    items, total = repo.get_all(db, skip=skip, limit=limit)
    return TransactionListResponse(total=total, items=items)


@router.get("/{id_transaction}", response_model=TransactionResponse)
def get_transaction(id_transaction: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_transaction)
    if not item:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return item


@router.post("/", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_transaction(data: TransactionCreate, db: Session = Depends(get_db)):
    return repo.create(db, data)


@router.put("/{id_transaction}", response_model=TransactionResponse)
def update_transaction(id_transaction: int, data: TransactionUpdate, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_transaction)
    if not item:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return repo.update(db, item, data)


@router.delete("/{id_transaction}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(id_transaction: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_transaction)
    if not item:
        raise HTTPException(status_code=404, detail="Transaction not found")
    repo.delete(db, item)