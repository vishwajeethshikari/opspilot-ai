
from fastapi import APIRouter
from apps.demo_infrastructure.services.product_service import get_product_health

router = APIRouter(
    prefix="/services/product",
    tags=["Product"]
)


@router.get("/health")
def product_health():
    return get_product_health()
from apps.demo_infrastructure.services.product_service import (
    create_product,
    get_all_products
)
@router.get("/products")
def list_products():
    return get_all_products()