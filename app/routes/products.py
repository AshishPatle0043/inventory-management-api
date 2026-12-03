
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import StockUpdate
from sqlalchemy import update
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlalchemy import asc, desc

from app.database import get_db
from app.models import Product
from app.schemas import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.get("/", response_model=Page[ProductResponse])
def get_products(
    search: str = "",
    sort_by: str = "id",
    order: str = "asc",
    db: Session = Depends(get_db)
):

    query = db.query(Product)

    # SEARCH
    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%")
            | Product.category.ilike(f"%{search}%")
        )

    # SORTING
    allowed_columns = {
        "id": Product.id,
        "name": Product.name,
        "price": Product.price,
        "stock": Product.stock
    }

    column = allowed_columns.get(sort_by)

    if column is None:
        raise HTTPException(400, "Invalid sorting field")

    if order.lower() == "asc":
        query = query.order_by(asc(column))
    elif order.lower() == "desc":
        query = query.order_by(desc(column))
    else:
        raise HTTPException(400, "Order must be asc or desc")

    # PAGINATION
    return paginate(query)



# ADD STOCK
@router.patch("/{product_id}/stock/add")
def add_stock(
    product_id: int,
    data: StockUpdate,
    db: Session = Depends(get_db)
):

    result = db.execute(
        update(Product)
        .where(Product.id == product_id)
        .values(stock=Product.stock + data.quantity)
    )

    if result.rowcount == 0:
        raise HTTPException(404, "Product not found")

    db.commit()

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    return {
        "message": "Stock added successfully",
        "product": product.name,
        "available_stock": product.stock
    }


# REDUCE STOCK
@router.patch("/{product_id}/stock/remove")
def remove_stock(
    product_id: int,
    data: StockUpdate,
    db: Session = Depends(get_db)
):

    result = db.execute(
        update(Product)
        .where(
            Product.id == product_id,
            Product.stock >= data.quantity
        )
        .values(stock=Product.stock - data.quantity)
    )

    if result.rowcount == 0:

        exists = db.query(Product.id).filter(
            Product.id == product_id
        ).first()

        if not exists:
            raise HTTPException(404, "Product not found")

        raise HTTPException(400, "Insufficient stock")

    db.commit()

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    return {
        "message": "Stock reduced successfully",
        "product": product.name,
        "available_stock": product.stock
    }


# CREATE PRODUCT
@router.post("/", response_model=ProductResponse, status_code=201)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    new_product = Product(**product.model_dump())

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


# GET ALL PRODUCTS
@router.get("/", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):

    return db.query(Product).all()


# GET PRODUCT BY ID
@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


# UPDATE PRODUCT
@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    data: ProductUpdate,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(404, "Product not found")

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)

    return product


# DELETE PRODUCT
@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(404, "Product not found")

    db.delete(product)
    db.commit()

    return {"message": "Product deleted successfully"}
