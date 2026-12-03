from pydantic import BaseModel, Field, ConfigDict


class ProductCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    category: str = Field(min_length=2, max_length=100)

    price: float = Field(ge=0)

    stock: int = Field(ge=0)


class ProductUpdate(BaseModel):

    name: str | None = Field(default=None, min_length=2, max_length=100)

    category: str | None = Field(default=None, min_length=2, max_length=100)

    price: float | None = Field(default=None, ge=0)

    stock: int | None = Field(default=None, ge=0)


class ProductResponse(BaseModel):

    id: int
    name: str
    category: str
    price: float
    stock: int

    model_config = ConfigDict(from_attributes=True)


class StockUpdate(BaseModel):

    quantity: int = Field(gt=0)