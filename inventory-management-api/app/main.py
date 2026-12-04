from fastapi import FastAPI
from fastapi_pagination import add_pagination
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate

from app.database import get_db
from app.models import Product

router = APIRouter()

@router.get("/products", response_model=Page[Product])
def get_products(
    search: str = "",
    sort_by: str = "id",
    order: str = "asc",
    db: Session = Depends(get_db)
):
    query = db.query(Product)

    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%")
        )

    allowed = {
        "id": Product.id,
        "name": Product.name,
        "price": Product.price,
        "stock": Product.stock
    }

    column = allowed.get(sort_by, Product.id)
    query = query.order_by(
        desc(column) if order.lower() == "desc"
        else asc(column)
    )

    return paginate(query)

app = FastAPI(title="Inventory Management API")

@app.get("/")
def home():
    return {"message": "Inventory API is running"}

add_pagination(app)