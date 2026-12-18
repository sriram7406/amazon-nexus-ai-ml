
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pandas as pd
import joblib

app = FastAPI(title="Amazon NexusAI ML API")

# Load trained models
return_data = joblib.load("ml/saved_models/return_model.pkl")
return_model = return_data["model"]
return_features = return_data["features"]

inventory_model = joblib.load(
    "ml/saved_models/inventory_model.pkl"
)


class ReturnInput(BaseModel):
    product_price: float = Field(gt=0)
    delivery_days: int = Field(ge=0)
    customer_rating: int = Field(ge=1, le=5)
    previous_returns: int = Field(ge=0)
    product_category: str = Field(min_length=1)


class InventoryInput(BaseModel):
    day_number: int = Field(ge=0)
    current_stock: int = Field(ge=0)


@app.get("/")
def home():
    return {"message": "NexusAI ML API is running"}

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "Amazon NexusAI ML API",
        "return_model": "loaded",
        "inventory_model": "loaded"
    }

@app.post("/predict-return")
def predict_return(data: ReturnInput):
    try:
        customer = pd.DataFrame([{
            "product_price": data.product_price,
            "delivery_days": data.delivery_days,
            "customer_rating": data.customer_rating,
            "previous_returns": data.previous_returns,
            "product_category": data.product_category
        }])

        customer = pd.get_dummies(
            customer,
            columns=["product_category"],
            dtype=int
        )

        customer = customer.reindex(
            columns=return_features,
            fill_value=0
        )

        prediction = int(return_model.predict(customer)[0])

        probability = float(
            return_model.predict_proba(customer)[0][1]
        )

        return {
            "prediction": prediction,
            "return_probability": round(probability, 4)
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@app.post("/predict-inventory")
def predict_inventory(data: InventoryInput):
    try:
        future_data = pd.DataFrame({
            "day_number": [data.day_number]
        })

        predicted_sales = float(
            inventory_model.predict(future_data)[0]
        )

        predicted_sales = max(0, predicted_sales)

        shortage = max(
            0,
            predicted_sales - data.current_stock
        )

        risk = (
            "HIGH"
            if data.current_stock < predicted_sales
            else "LOW"
        )

        return {
            "predicted_sales": round(predicted_sales, 2),
            "current_stock": data.current_stock,
            "additional_stock_required": round(shortage, 2),
            "risk_level": risk
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        )
