from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class CategoryBase(BaseModel):
   id_user: int = Field(gt=0, examples=[1])
   category_name: str = Field(min_length=1, max_length=50, examples=["Makanan"])

class CategoryCreate(CategoryBase):
   pass

class CategoryUpdate(CategoryBase):
   pass

class CategoryResponse(CategoryBase):
   model_config = ConfigDict(from_attributes=True)
   id_category: int
   created_at: datetime

class CategoryListResponse(BaseModel):
   total: int
   items: list[CategoryResponse]