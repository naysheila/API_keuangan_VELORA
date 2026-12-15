from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class BudgetAllocationBase(BaseModel):
    id_user: int = Field(gt=0, examples=[1])
    id_category: int = Field(gt=0, examples=[1])
    period_month: date = Field(examples=["2026-12-01"])
    percentage: Decimal | None = Field(default=None, ge=0, le=100, examples=[30.00])
    allocation_amount: Decimal = Field(gt=0, examples=[1500000])


class BudgetAllocationCreate(BudgetAllocationBase):
    pass


class BudgetAllocationUpdate(BudgetAllocationBase):
    pass


class BudgetAllocationResponse(BudgetAllocationBase):
    model_config = ConfigDict(from_attributes=True)

    id_allocation: int
    created_at: datetime


class BudgetAllocationListResponse(BaseModel):
    total: int
    items: list[BudgetAllocationResponse]