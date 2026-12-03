from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    CheckConstraint
)

from app.database import Base


class Product(Base):

    __tablename__ = "products"

    __table_args__ = (
        CheckConstraint("price >= 0"),
        CheckConstraint("stock >= 0"),
    )

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100),
        nullable=False,
        index=True
    )

    category = Column(
        String(100),
        nullable=False,
        index=True
    )

    price = Column(
        Float,
        nullable=False
    )

    stock = Column(
        Integer,
        default=0,
        nullable=False
    )