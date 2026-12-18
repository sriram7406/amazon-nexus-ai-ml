# Amazon NexusAI - ML API Integration Guide

## API Base URL

<http://127.0.0.1:8000>

## Start the ML API

From the project root, run:

```bash
uvicorn ml_api.main:app --reload
```

## Return Prediction

Method: POST

Endpoint: `/predict-return`

Request body:

```json
{
  "product_price": 1500,
  "delivery_days": 4,
  "customer_rating": 3,
  "previous_returns": 2,
  "product_category": "Electronics"
}
```

## Inventory Prediction

Method: POST

Endpoint: `/predict-inventory`

Request body:

```json
{
  "day_number": 15,
  "current_stock": 10
}
```

## API Documentation

<http://127.0.0.1:8000/docs>

## Integration Notes

- The backend should send JSON requests to the ML API.
- The backend should read the JSON responses from the ML API.
- Confirm the request and response formats with Member 3 before integration.
- `127.0.0.1` works only when the backend and ML API run on the same computer.
