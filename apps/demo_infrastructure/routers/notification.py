
from fastapi import APIRouter
from apps.demo_infrastructure.services.notification_service import get_notification_health

router = APIRouter(
    prefix="/services/notification",
    tags=["Notification"]
)


@router.get("/health")
def notification_health():
    return get_notification_health()
