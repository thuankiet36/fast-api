from app.schemas.user import UserCreate, UserResponse

class UserService:
    def create_user(self, user: UserCreate) -> UserResponse:
        return UserResponse(
            id=1,
            name=user.name,
            age=user.age
        )
    
    def get_user(selft, user_id: int) -> UserResponse:
        return UserResponse(
            id=user_id,
            name="Kiet",
            age=31
        )