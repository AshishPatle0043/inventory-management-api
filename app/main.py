from fastapi import FastAPI
from fastapi_pagination import add_pagination
from app.database import Base, engine
from app import models
from app.routes import products

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Inventory Management API",
    description="Product and Stock Management System",
    version="1.0.0"
)

app.include_router(products.router)


@app.get("/")
def home():

    return {
        "message": "Inventory Management API is running"
    }
add_pagination(app)