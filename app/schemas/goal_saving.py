from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class GoalSavingBase(BaseModel):
    id_goal: int = Field(gt=0, examples=[1])
    amount: Decimal = Field(gt=0, examples=[500000])
    saved_date: datetime = Field(examples=["2026-12-13T10:00:00"])
    notes: str | None = Field(default=None, examples=["Setoran tabungan pertama"])


class GoalSavingCreate(GoalSavingBase):
    pass


class GoalSavingUpdate(GoalSavingBase):
    pass


class GoalSavingResponse(GoalSavingBase):
    model_config = ConfigDict(from_attributes=True)

    id_gs: int
    created_at: datetime


class GoalSavingListResponse(BaseModel):
    total: int
    items: list[GoalSavingResponse]