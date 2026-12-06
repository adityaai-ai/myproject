from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.product import Product, ProductCreate
from app.services import product_service


router = APIRouter(prefix="/products", tags=["products"])


@router.get("/", response_model=list[Product])
def list_products(db: Session = Depends(get_db)) -> list[Product]:
    return product_service.list_products(db)


@router.post("/", response_model=Product, status_code=201)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)) -> Product:
    return product_service.create_product(db, payload)
