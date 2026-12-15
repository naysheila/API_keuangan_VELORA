"""
API v1 "blueprint" (the FastAPI equivalent of a Flask Blueprint).

Each version of your API is an `APIRouter`. `main.py` includes it under
the `/api/v1` prefix, so URLs look like: `/api/v1/authors`.

To add a new resource (e.g. books), create `endpoints/books.py`,
build a router there, and register it in the list below. That's it.
"""
from fastapi import APIRouter
from app.api.v1.endpoints import categories, users, goals, goals_savings, transactions, budget_allocations

api_router = APIRouter()

api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(categories.router, prefix="/categories", tags=["Categories"])
api_router.include_router(goals.router, prefix="/goals", tags=["Goals"])
api_router.include_router(goals_savings.router, prefix="/goals-savings", tags=["Goals Savings"])
api_router.include_router(transactions.router, prefix="/transactions", tags=["Transactions"])
api_router.include_router(
    budget_allocations.router, prefix="/budget-allocations", tags=["Budget Allocations"]
)
