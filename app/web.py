from pathlib import Path

from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.product_service import list_products
from app.services.user_service import list_users


router = APIRouter()
templates = Jinja2Templates(directory=Path(__file__).resolve().parent / "templates")


@router.get("/", include_in_schema=False)
def dashboard(request: Request, db: Session = Depends(get_db)):
    users = list_users(db)
    products = list_products(db)
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={"users": users, "products": products},
    )
