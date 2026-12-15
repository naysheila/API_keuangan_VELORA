from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import DateTime, Integer, String, func, Date, ForeignKey, Enum, Numeric
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base

class Goal(Base):
    __tablename__ = "goals"

    id_goal: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True)
    id_user: Mapped[int] = mapped_column(
            Integer, ForeignKey("users.id_user", ondelete="CASCADE"), nullable=False
        )
    goal_name: Mapped[str]= mapped_column(String(50),  nullable=False)
    target_amount: Mapped[Decimal]= mapped_column(String(100), nullable=False)
    deadline: Mapped[date | None]= mapped_column(Date, nullable=True)
    status: Mapped[str]=mapped_column(
        Enum("berjalan", "tercapai", "dibatalkan", name="goals_status"),
        nullable=False,
        server_default="berjalan"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.now()
    )