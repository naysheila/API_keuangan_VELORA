from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.repositories import user_repository as repo
from app.schemas.user import UserCreate, UserListResponse, UserResponse, UserUpdate

router = APIRouter()


@router.get("", response_model=UserListResponse, summary="List all users")
def list_users(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
) -> UserListResponse:
    items, total = repo.get_all(db, skip=skip, limit=limit)
    return UserListResponse(total=total, items=items)


@router.get("/{id_user}", response_model=UserResponse, summary="Get one user")
def get_user(id_user: int, db: Session = Depends(get_db)) -> UserResponse:
    item = repo.get_by_id(db, id_user)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return item


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED, summary="Create a user")
def create_user(data: UserCreate, db: Session = Depends(get_db)) -> UserResponse:
    return repo.create(db, data)


@router.put("/{id_user}", response_model=UserResponse, summary="Update a user")
def update_user(id_user: int, data: UserUpdate, db: Session = Depends(get_db)) -> UserResponse:
    item = repo.get_by_id(db, id_user)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return repo.update(db, item, data)


@router.delete("/{id_user}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a user")
def delete_user(id_user: int, db: Session = Depends(get_db)) -> None:
    item = repo.get_by_id(db, id_user)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    repo.delete(db, item)