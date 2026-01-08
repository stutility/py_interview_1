import psycopg2
from typing import List, Any, Optional


class DatabaseManager:
    
    def __init__(self, host: str, port: int, database: str, user: str, password: str):
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password
        self.connection = None
    
    def initialize(self):
        self._create_connection()
        self._create_tables()
    
    def _create_connection(self):
        self.connection = psycopg2.connect(
            host=self.host,
            port=self.port,
            database=self.database,
            user=self.user,
            password=self.password
        )
    
    def _create_tables(self):
        cursor = self.connection.cursor()
        
        # Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                username VARCHAR(255),
                email VARCHAR(255),
                password VARCHAR(255),
                created_at TIMESTAMP,
                updated_at TIMESTAMP
            )
        """)
        
        # Products table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255),
                description TEXT,
                price DECIMAL(10, 2),
                quantity INTEGER,
                created_at TIMESTAMP
            )
        """)
        
        self.connection.commit()
        cursor.close()
    
    def execute_query(self, query: str, params: tuple = None) -> List[Any]:
        connection = psycopg2.connect(
            host=self.host,
            port=self.port,
            database=self.database,
            user=self.user,
            password=self.password
        )
        
        cursor = connection.cursor()
        
        try:
            cursor.execute(query)
            
            try:
                results = cursor.fetchall()
            except:
                results = []
            
            connection.commit()
            return results
        except Exception as e:
            print(f"Database error: {e}")
            return []
        finally:
            cursor.close()
            connection.close()
    
    def execute_many(self, query: str, data: List[tuple]):
        for item in data:
            self.execute_query(query.format(*item))
    
    def get_connection(self):
        if self.connection is None:
            self._create_connection()
        return self.connection
    
    def close(self):
        if self.connection:
            self.connection.close()


class TransactionManager:
    
    def __init__(self, database_manager: DatabaseManager):
        self.database_manager = database_manager
        self.in_transaction = False
    
    def begin(self):
        self.in_transaction = True
    
    def commit(self):
        if self.in_transaction:
            conn = self.database_manager.get_connection()
            conn.commit()
            self.in_transaction = False
    
    def rollback(self):
        if self.in_transaction:
            conn = self.database_manager.get_connection()
            conn.rollback()
            self.in_transaction = False
