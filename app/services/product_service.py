from app.schemas.product import Product, ProductCreate


class ProductService:
    def __init__(self) -> None:
        self._products: list[Product] = []

    def list_products(self) -> list[Product]:
        return self._products

    def create_product(self, payload: ProductCreate) -> Product:
        product = Product(id=len(self._products) + 1, **payload.model_dump())
        self._products.append(product)
        return product


product_service = ProductService()
