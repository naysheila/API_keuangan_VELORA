from datetime import date, datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class GoalBase(BaseModel):
   id_user: int = Field(gt=0, examples=[1])
   goal_name: str = Field(min_length=1, max_length=100, examples=["Dana Darurat"])
   target_amount: Decimal = Field(gt=0, examples=[500000])
   deadline: date | None = Field(default=None, examples=["2027-07-23"])
   status: Literal["berjalan", "tercapai", "dibatalkan"] = Field(
      default="berjalan", examples=["berjalan"]
   )

class GoalCreate(GoalBase):
   pass

class GoalUpdate(GoalBase):
   pass

class GoalResponse(GoalBase):
   model_config = ConfigDict(from_attributes=True)
   id_category: int
   created_at: datetime

class GoalListResponse(BaseModel):
   total: int
   items: list[GoalResponse]