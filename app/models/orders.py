

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin, UUIDMixin 


class Order(Base, UUIDMixin, TimestampMixin): 
    __tablename__ = "orders"

    status: Mapped[str] = mapped_column(String(20))
    