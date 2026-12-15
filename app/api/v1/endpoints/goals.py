from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import goal_repository as repo
from app.schemas.goal import (
    GoalCreate,
    GoalListResponse,
    GoalResponse,
    GoalUpdate,
)

router = APIRouter()


@router.get("/", response_model=GoalListResponse)
def list_goals(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    items, total = repo.get_all(db, skip=skip, limit=limit)
    return GoalListResponse(total=total, items=items)


@router.get("/{id_goal}", response_model=GoalResponse)
def get_goal(id_goal: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_goal)
    if not item:
        raise HTTPException(status_code=404, detail="Goal not found")
    return item


@router.post("/", response_model=GoalResponse, status_code=status.HTTP_201_CREATED)
def create_goal(data: GoalCreate, db: Session = Depends(get_db)):
    return repo.create(db, data)


@router.put("/{id_goal}", response_model=GoalResponse)
def update_goal(id_goal: int, data: GoalUpdate, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_goal)
    if not item:
        raise HTTPException(status_code=404, detail="Goal not found")
    return repo.update(db, item, data)


@router.delete("/{id_goal}", status_code=status.HTTP_204_NO_CONTENT)
def delete_goal(id_goal: int, db: Session = Depends(get_db)):
    item = repo.get_by_id(db, id_goal)
    if not item:
        raise HTTPException(status_code=404, detail="Goal not found")
    repo.delete(db, item)