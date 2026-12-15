from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import goal_saving_repository as repo
from app.schemas.goal_saving import (
    GoalSavingCreate,
    GoalSavingListResponse,
    GoalSavingResponse,
    GoalSavingUpdate,
)

router = APIRouter()


@router.get("/", response_model=GoalSavingListResponse)
def list_goals_savings(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    items, total = repo.get_all(db, skip=skip, limit=limit)
    return GoalSavingListResponse(total=total, items=items)


@router.get("/{id_gs}", response_model=GoalSavingResponse)
def get_goal_saving(id_gs: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_gs)
    if not item:
        raise HTTPException(status_code=404, detail="Goal saving not found")
    return item


@router.post("/", response_model=GoalSavingResponse, status_code=status.HTTP_201_CREATED)
def create_goal_saving(data: GoalSavingCreate, db: Session = Depends(get_db)):
    return repo.create(db, data)


@router.put("/{id_gs}", response_model=GoalSavingResponse)
def update_goal_saving(id_gs: int, data: GoalSavingUpdate, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_gs)
    if not item:
        raise HTTPException(status_code=404, detail="Goal saving not found")
    return repo.update(db, item, data)


@router.delete("/{id_gs}", status_code=status.HTTP_204_NO_CONTENT)
def delete_goal_saving(id_gs: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_gs)
    if not item:
        raise HTTPException(status_code=404, detail="Goal saving not found")
    repo.delete(db, item)