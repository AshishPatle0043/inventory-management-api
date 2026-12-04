
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


# Base Product Schema

class ProductBase(BaseModel):
    name: str = Field(
        ...,
        min_length=1,
        max_length=100
    )

    category: str = Field(
        ...,
        min_length=1,
        max_length=100
    )

    price: float = Field(..., gt=0)

    stock: int = Field(..., ge=0)


# Create Product Schema

class ProductCreate(ProductBase):
    pass


# Update Product Schema

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    category: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    price: Optional[float] = Field(
        default=None,
        gt=0
    )

    stock: Optional[int] = Field(
        default=None,
        ge=0
    )


# Product Response Schema

class ProductResponse(ProductBase):
    id: int

    model_config = ConfigDict(
        from_attributes=True
    )


# Stock Management Schema

class StockUpdate(BaseModel):
    quantity: int = Field(..., gt=0)
