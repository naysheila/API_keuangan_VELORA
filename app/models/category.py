from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base

class Category(Base):
    __tablename__ = "categories"

    id_category: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True)
    id_user: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id_user", ondelete="CASCADE"), nullable=False
    )
    category_name: Mapped[str]= mapped_column(String(50),  nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, server_default=func.now()
                                                 

)