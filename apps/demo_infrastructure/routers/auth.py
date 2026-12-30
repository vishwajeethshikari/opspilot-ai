from fastapi import APIRouter
from apps.demo_infrastructure.services.auth_service import get_auth_health

router = APIRouter(
    prefix="/services/auth",
    tags=["Authentication"]
)


@router.get("/health")
def auth_health():
    return get_auth_health()