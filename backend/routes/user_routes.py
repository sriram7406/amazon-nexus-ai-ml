
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr

from database.connection import db
from database.security import hash_password, verify_password
from database.jwt_handler import create_access_token, get_current_user
from schemas.user import User

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

users_collection = db["users"]


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# USER REGISTRATION
@router.post("/register")
def register_user(user: User):

    email = str(user.email).lower()

    existing_user = users_collection.find_one({
        "email": email
    })

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    user_data = {
        "name": user.name,
        "email": email,
        "password": hash_password(user.password),
        "role": "user"
    }

    result = users_collection.insert_one(user_data)

    return {
        "message": "User registered successfully",
        "user_id": str(result.inserted_id),
        "name": user.name,
        "email": email
    }


# USER LOGIN
@router.post("/login")
def login_user(credentials: UserLogin):

    email = str(credentials.email).lower()

    user = users_collection.find_one({
        "email": email
    })

    if not user or not verify_password(
        credentials.password,
        user["password"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token({
        "sub": str(user["_id"])
    })

    return {
        "message": "Login successful",
        "user_id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"],
        "role": user.get("role", "user"),
        "access_token": access_token,
        "token_type": "bearer"
    }


# GET LOGGED-IN USER PROFILE
@router.get("/me")
def get_my_profile(
    current_user: dict = Depends(get_current_user)
):

    return {
        "message": "User profile retrieved successfully",
        "user_id": str(current_user["_id"]),
        "name": current_user["name"],
        "email": current_user["email"],
        "role": current_user.get("role", "user")
    }
