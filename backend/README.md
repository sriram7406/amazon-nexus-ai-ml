# Amazon NexusAI – Backend

## Project Overview
Amazon NexusAI is an AI-powered e-commerce backend built using FastAPI and MongoDB. It provides APIs for user authentication, product management, shopping carts, orders, and payments.

## Technologies Used
- Python
- FastAPI
- MongoDB Atlas
- PyMongo
- JWT Authentication
- Argon2 Password Hashing
- Pytest

## Main Modules
1. User Registration and Login
2. JWT Authentication
3. Product Management
4. Shopping Cart Management
5. Order Management
6. Order Cancellation and Status Updates
7. Payment Management
8. Admin Authorization

## Run the Backend

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Start the server:

```powershell
python -m uvicorn main:app --reload
```

## API Documentation

Open Swagger UI:

http://127.0.0.1:8000/docs

## Run Tests

```powershell
python -m pytest tests/ -v
```

## Database
MongoDB Atlas is used to store user, product, cart, order, and payment data.

## Security
- Passwords are stored as hashes.
- JWT tokens are used for authentication.
- Admin-only operations use role-based authorization.
- Database credentials and secret keys are stored in environment variables.

## Project Scope
This repository contains the backend implementation of Amazon NexusAI.
