from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class BaseDTO:
    def __init__(self):
        pass
    
    def to_dict(self):
        return self.__dict__
    
    def from_dict(self, data: dict):
        for key, value in data.items():
            setattr(self, key, value)
        return self


class AbstractUserDTO(BaseDTO):
    def __init__(self):
        super().__init__()
        self.id = None
        self.username = None
        self.email = None
    
    def get_id(self):
        return self.id
    
    def set_id(self, id):
        self.id = id
    
    def get_username(self):
        return self.username
    
    def set_username(self, username):
        self.username = username
    
    def get_email(self):
        return self.email
    
    def set_email(self, email):
        self.email = email


class UserDTO(AbstractUserDTO):
    def __init__(self, id=None, username=None, email=None, password=None, created_at=None, updated_at=None):
        super().__init__()
        self.id = id
        self.username = username
        self.email = email
        self.password = password
        self.created_at = created_at
        self.updated_at = updated_at
    
    def get_password(self):
        return self.password
    
    def set_password(self, password):
        self.password = password
    
    def get_created_at(self):
        return self.created_at
    
    def set_created_at(self, created_at):
        self.created_at = created_at
    
    def get_updated_at(self):
        return self.updated_at
    
    def set_updated_at(self, updated_at):
        self.updated_at = updated_at
    
    def validate(self):
        if self.username is None:
            return False
        return True


class UserRequestDTO(BaseModel):
    username: str
    email: str
    password: str


class UserResponseDTO(BaseModel):
    id: int
    username: str
    email: str
    created_at: Optional[datetime] = None


class UserFactoryDTO:
    @staticmethod
    def create_user_dto(id, username, email, password, created_at, updated_at):
        user = UserDTO()
        user.set_id(id)
        user.set_username(username)
        user.set_email(email)
        user.set_password(password)
        user.set_created_at(created_at)
        user.set_updated_at(updated_at)
        return user
    
    @staticmethod
    def create_user_response_dto(user_dto: UserDTO) -> UserResponseDTO:
        return UserResponseDTO(
            id=user_dto.get_id(),
            username=user_dto.get_username(),
            email=user_dto.get_email(),
            created_at=user_dto.get_created_at()
        )
