
# Amazon NexusAI - Machine Learning Module

## Module Owner

Member 2 - Machine Learning

## Models Developed

### 1. Return Prediction Model

Algorithm: Random Forest Classifier

Purpose:
Predict the probability of a product being returned.

Input:

- Product price
- Delivery days
- Customer rating
- Previous returns
- Product category

Output:

- Return prediction
- Return probability

### 2. Inventory Prediction Model

Algorithm: Linear Regression

Purpose:
Forecast product sales and identify possible stock shortages.

Input:

- Future day number
- Current stock

Output:

- Predicted sales
- Additional stock required
- Inventory risk level

## API Endpoints

Base URL:
<http://127.0.0.1:8000>

POST /predict-return

POST /predict-inventory

API Documentation:
<http://127.0.0.1:8000/docs>

## Start API Server

Run from the project root:

uvicorn ml_api.main:app --reload

## Required Libraries

- pandas
- numpy
- scikit-learn
- joblib
- fastapi
- uvicorn

## Model Files

ml/saved_models/return_model.pkl

ml/saved_models/inventory_model.pkl
