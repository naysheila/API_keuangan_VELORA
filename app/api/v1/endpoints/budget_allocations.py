from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import budget_allocation_repository as repo
from app.schemas.budget_allocation import (
    BudgetAllocationCreate,
    BudgetAllocationListResponse,
    BudgetAllocationResponse,
    BudgetAllocationUpdate,
)

router = APIRouter()


@router.get("/", response_model=BudgetAllocationListResponse)
def list_budget_allocations(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    items, total = repo.get_all(db, skip=skip, limit=limit)
    return BudgetAllocationListResponse(total=total, items=items)


@router.get("/{id_allocation}", response_model=BudgetAllocationResponse)
def get_budget_allocation(id_allocation: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_allocation)
    if not item:
        raise HTTPException(status_code=404, detail="Budget allocation not found")
    return item


@router.post("/", response_model=BudgetAllocationResponse, status_code=status.HTTP_201_CREATED)
def create_budget_allocation(data: BudgetAllocationCreate, db: Session = Depends(get_db)):
    return repo.create(db, data)


@router.put("/{id_allocation}", response_model=BudgetAllocationResponse)
def update_budget_allocation(
    id_allocation: int, data: BudgetAllocationUpdate, db: Session = Depends(get_db)
):
    item = repo.get_by_id(db, id_allocation)
    if not item:
        raise HTTPException(status_code=404, detail="Budget allocation not found")
    return repo.update(db, item, data)


@router.delete("/{id_allocation}", status_code=status.HTTP_204_NO_CONTENT)
def delete_budget_allocation(id_allocation: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_allocation)
    if not item:
        raise HTTPException(status_code=404, detail="Budget allocation not found")
    repo.delete(db, item)