from app.repositories.user_repository import UserRepository
from app.core.security import hash_password
from app.entities.errors import PermissionDenied, UsernameAlreadyExists

class CreateService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def create_user(self, current_user, data):
        if current_user.role.name != "ADMIN":
            raise PermissionDenied("Admin privileges required")

        if self.repo.find_by_username(data.username):
            raise UsernameAlreadyExists("Username already exists")

        return self.repo.create_user(
            username=data.username,
            email=data.email,
            password_hash=hash_password(data.password)
        )
