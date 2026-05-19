from fastapi import APIRouter, HTTPException, status
from ...schemas.auth_schema import UserCreate, Token
from ...services.auth_service import (
    user_exists,
    create_user,
    authenticate_user,
    create_access_token,
)

router = APIRouter()


@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
def register(user_in: UserCreate):
    if user_exists():
        raise HTTPException(status_code=400, detail="An account already exists. Please log in.")
    create_user(user_in.username, user_in.password)
    token = create_access_token({"sub": user_in.username})
    return {"access_token": token, "token_type": "bearer"}


@router.post("/login", response_model=Token)
def login(user_in: UserCreate):
    username = authenticate_user(user_in.username, user_in.password)
    if not username:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = create_access_token({"sub": username})
    return {"access_token": token, "token_type": "bearer"}
