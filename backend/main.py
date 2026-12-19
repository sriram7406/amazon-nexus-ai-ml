from fastapi import FastAPI
from routes.product_routes import router
from routes.user_routes import router as user_router
from database.connection import check_database_connection
from routes.order import router as order_router
from routes.payment import router as payment_router
app = FastAPI(title="Amazon NexusAI Backend")

app.include_router(router)
app.include_router(user_router)

@app.get("/")
def home():
    return {"message": "Amazon NexusAI Backend is running!"}

@app.get("/health")
def health():
    connected = check_database_connection()
    return {
        "status": "healthy" if connected else "unhealthy",
        "database": connected
    }
from routes.cart import router as cart_router

app.include_router(cart_router)
app.include_router(order_router)
app.include_router(payment_router)