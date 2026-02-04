from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.auth_schema import LoginRequest, TokenResponse
from app.schemas.CreateUser_schema import CreateUserRequest,CreateUserResponse, ErrorCreateUserResponse
from app.core.security import get_current_user,get_db

from app.repositories.user_repository import UserRepository
from app.services.create_Service import CreateService
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])



@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    service = AuthService(repo)

    token = service.login(data.username, data.password)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"access_token": token}

@router.post(
    "/create",
    response_model=CreateUserResponse,
    responses={400: {"model": ErrorCreateUserResponse}},
    status_code=201
)
def create_user(
    request: CreateUserRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = CreateService(UserRepository(db))
    user = service.create_user(current_user, request)
    return user
