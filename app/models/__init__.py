# Import models here so `Base.metadata.create_all()` (and Alembic later)
# can see every table when the app starts.
from app.models.author import Author  # noqa: F401
from app.models.user import User
from app.models.category import Category
from app.models.goal import Goal
from app.models.goal_saving import GoalSaving
from app.models.transaction import Transaction
from app.models.budget_allocation import BudgetAllocation