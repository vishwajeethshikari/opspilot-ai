
from fastapi import FastAPI

# Import all five routers
from apps.demo_infrastructure.routers import (
    auth,
    product,
    order,
    payment,
    notification
)

# Create FastAPI application
app = FastAPI(
    title="DemoCommerce Infrastructure",
    description="Simulated e-commerce services for OpsPilot AI",
    version="1.0.0"
)

# Register all routers
app.include_router(auth.router)
app.include_router(product.router)
app.include_router(order.router)
app.include_router(payment.router)
app.include_router(notification.router)


# Root endpoint
@app.get("/")
def home():
    return {
        "application": "DemoCommerce",
        "status": "running",
        "message": "Infrastructure is ready"
    }
