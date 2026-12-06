from fastapi import FastAPI

from app.api.router import api_router


app = FastAPI(
    title="Ecommerce API",
    description="API for managing users and products in an e-commerce application.",
)

app.include_router(api_router)


@app.get("/", tags=["health"])
def home() -> dict[str, str]:
    return {"message": "healty"} 