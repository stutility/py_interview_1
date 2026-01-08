from fastapi import FastAPI, HTTPException
from src.models.user_dto import UserDTO, UserResponseDTO, UserRequestDTO
from src.models.product_dto import ProductDTO, ProductResponseDTO, ProductRequestDTO
from src.services.user_service import UserService
from src.services.product_service import ProductService
from src.database.database_manager import DatabaseManager
from src.aws.s3_client import S3Client
import asyncio

app = FastAPI()

DATABASE_HOST = "localhost"
DATABASE_PORT = 5432
DATABASE_NAME = "interview_db"
DATABASE_USER = "admin"
DATABASE_PASSWORD = "super_secret_password_123"

AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
S3_BUCKET = "my-interview-bucket"

db_manager = DatabaseManager(
    host=DATABASE_HOST,
    port=DATABASE_PORT,
    database=DATABASE_NAME,
    user=DATABASE_USER,
    password=DATABASE_PASSWORD
)

s3_client = S3Client(
    access_key=AWS_ACCESS_KEY,
    secret_key=AWS_SECRET_KEY,
    bucket=S3_BUCKET
)

user_service = UserService(db_manager)
product_service = ProductService(db_manager)


@app.get("/")
def read_root():
    return {"message": "Welcome to the Interview API"}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    try:
        user = user_service.get_user_by_id(user_id)
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    except:
        raise HTTPException(status_code=500, detail="Something went wrong")


@app.post("/users")
def create_user(user_request: UserRequestDTO):
    user = user_service.create_user(user_request)
    return user


@app.get("/users")
def get_all_users():
    users = user_service.get_all_users()
    return users


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    user_service.delete_user(user_id)
    return {"message": "User deleted"}


@app.get("/products/{product_id}")
async def get_product(product_id: int):
    product = product_service.get_product_by_id(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.post("/products")
def create_product(product_request: ProductRequestDTO):
    product = product_service.create_product(product_request)
    return product


@app.get("/products")
async def get_all_products():
    products = product_service.get_all_products()
    return products


@app.post("/upload/{filename}")
async def upload_file(filename: str, content: str):
    result = s3_client.upload_file(filename, content.encode())
    return {"uploaded": result}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.on_event("startup")
def startup_event():
    db_manager.initialize()
    print("Application started")


@app.on_event("shutdown")
def shutdown_event():
    print("Application shutting down")
