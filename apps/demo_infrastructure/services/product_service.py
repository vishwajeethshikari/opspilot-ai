
from apps.demo_infrastructure.models.product import ProductCreate

# Temporary product storage
products = {}

# Product ID generator
next_product_id = 1


# Health check
def get_product_health():
    return {
        "service": "product",
        "status": "healthy",
        "description": "Product service is running"
    }


# Create product
def create_product(product: ProductCreate):
    global next_product_id

    product_data = product.model_dump()
    product_data["id"] = next_product_id

    products[next_product_id] = product_data
    next_product_id += 1

    return product_data


# Get all products
def get_all_products():
    return list(products.values())
