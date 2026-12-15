from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import category_repository as repo
from app.schemas.category import (
    CategoryCreate,
    CategoryListResponse,
    CategoryResponse,
    CategoryUpdate,
)

router = APIRouter()


@router.get("/", response_model=CategoryListResponse)
def list_categories(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    items, total = repo.get_all(db, skip=skip, limit=limit)
    return CategoryListResponse(total=total, items=items)


@router.get("/{id_category}", response_model=CategoryResponse)
def get_category(id_category: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_category)
    if not item:
        raise HTTPException(status_code=404, detail="Category not found")
    return item


@router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_category(data: CategoryCreate, db: Session = Depends(get_db)):
    return repo.create(db, data)


@router.put("/{id_category}", response_model=CategoryResponse)
def update_category(id_category: int, data: CategoryUpdate, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_category)
    if not item:
        raise HTTPException(status_code=404, detail="Category not found")
    return repo.update(db, item, data)


@router.delete("/{id_category}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(id_category: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_category)
    if not item:
        raise HTTPException(status_code=404, detail="Category not found")
    repo.delete(db, item)