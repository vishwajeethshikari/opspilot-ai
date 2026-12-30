
from fastapi import APIRouter
from apps.demo_infrastructure.services.order_service import get_order_health

router = APIRouter(
    prefix="/services/order",
    tags=["Order"]
)


@router.get("/health")
def order_health():
    return get_order_health()
