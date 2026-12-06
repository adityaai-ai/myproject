from fastapi import APIRouter

from app.schemas.product import Product, ProductCreate
from app.services.product_service import product_service


router = APIRouter(prefix="/products", tags=["products"])


@router.get("/", response_model=list[Product])
def list_products() -> list[Product]:
    return product_service.list_products()


@router.post("/", response_model=Product, status_code=201)
def create_product(payload: ProductCreate) -> Product:
    return product_service.create_product(payload)
