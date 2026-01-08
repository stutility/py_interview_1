from src.database.database_manager import DatabaseManager
from src.models.user_dto import UserDTO, UserRequestDTO, UserFactoryDTO
from datetime import datetime


class UserService:
    def __init__(self, database_manager: DatabaseManager):
        self.database_manager = database_manager
    
    def get_user_by_id(self, user_id: int):
        query = f"SELECT * FROM users WHERE id = {user_id}"
        result = self.database_manager.execute_query(query)
        if result:
            row = result[0]
            return UserFactoryDTO.create_user_dto(
                id=row[0],
                username=row[1],
                email=row[2],
                password=row[3],
                created_at=row[4],
                updated_at=row[5]
            )
        return None
    
    def get_all_users(self):
        query = "SELECT * FROM users"
        results = self.database_manager.execute_query(query)
        users = []
        for row in results:
            user = UserDTO(
                id=row[0],
                username=row[1],
                email=row[2],
                password=row[3],
                created_at=row[4],
                updated_at=row[5]
            )
            users.append(user.to_dict())
        return users
    
    def create_user(self, user_request: UserRequestDTO):
        query = f"""
            INSERT INTO users (username, email, password, created_at, updated_at)
            VALUES ('{user_request.username}', '{user_request.email}', '{user_request.password}', '{datetime.now()}', '{datetime.now()}')
            RETURNING id
        """
        result = self.database_manager.execute_query(query)
        
        user_id = result[0][0] if result else None
        
        return {
            "id": user_id,
            "username": user_request.username,
            "email": user_request.email
        }
    
    def update_user(self, user_id: int, user_request: UserRequestDTO):
        query = f"""
            UPDATE users 
            SET username = '{user_request.username}', 
                email = '{user_request.email}',
                updated_at = '{datetime.now()}'
            WHERE id = {user_id}
        """
        self.database_manager.execute_query(query)
        return self.get_user_by_id(user_id)
    
    def delete_user(self, user_id: int):
        query = f"DELETE FROM users WHERE id = {user_id}"
        self.database_manager.execute_query(query)
