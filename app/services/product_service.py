from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.product import ProductModel
from app.schemas.product import ProductCreate


def list_products(db: Session) -> list[ProductModel]:
    return list(db.scalars(select(ProductModel).order_by(ProductModel.id.desc())))


def create_product(db: Session, payload: ProductCreate) -> ProductModel:
    product = ProductModel(**payload.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product
