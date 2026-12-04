
from fastapi import FastAPI

from backend.routes.products import router as product_router


app = FastAPI(
    title="Cheeky Basket E-Commerce API",
    description="Backend REST API for Cheeky Basket E-Commerce",
    version="1.0.0"
)


app.include_router(product_router)


@app.get("/")
def home():
    return {
        "company": "Cheeky Basket E-Commerce",
        "message": "Welcome to our E-Commerce API!",
        "status": "Application is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "API is working properly"
    }
