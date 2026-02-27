from fastapi import APIRouter
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import UserService

router = APIRouter()
user_service = UserService()

@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate):
    return user_service.create_user(user)

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    return user_service.get_user(user_id)