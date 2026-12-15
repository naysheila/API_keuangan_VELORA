from datetime import date, datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class TransactionBase(BaseModel):
    id_user: int = Field(gt=0, examples=[1])
    id_category: int = Field(gt=0, examples=[1])
    transaction_name: str = Field(min_length=1, max_length=100, examples=["Makan Siang"])
    type: Literal["pemasukan", "pengeluaran"] = Field(examples=["pengeluaran"])
    amount: Decimal = Field(gt=0, examples=[25000])
    transaction_date: date = Field(examples=["2026-12-14"])
    notes: str | None = Field(default=None, examples=["Nasi campur di kantin"])


class TransactionCreate(TransactionBase):
    pass


class TransactionUpdate(TransactionBase):
    pass


class TransactionResponse(TransactionBase):
    model_config = ConfigDict(from_attributes=True)

    id_transaction: int
    created_at: datetime


class TransactionListResponse(BaseModel):
    total: int
    items: list[TransactionResponse]