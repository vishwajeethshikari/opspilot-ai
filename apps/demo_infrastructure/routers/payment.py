
from fastapi import APIRouter
from apps.demo_infrastructure.services.payment_service import get_payment_health

router = APIRouter(
    prefix="/services/payment",
    tags=["Payment"]
)


@router.get("/health")
def payment_health():
    return get_payment_health()
