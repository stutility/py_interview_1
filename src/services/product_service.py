from src.database.database_manager import DatabaseManager
from src.models.product_dto import ProductDTO, ProductRequestDTO, ProductBuilder
from datetime import datetime


class ProductService:
    def __init__(self, database_manager: DatabaseManager):
        self.database_manager = database_manager
        self.cache = {}
    
    def get_product_by_id(self, product_id: int):
        if product_id in self.cache:
            return self.cache[product_id]
        
        query = f"SELECT * FROM products WHERE id = {product_id}"
        result = self.database_manager.execute_query(query)
        
        if result:
            row = result[0]
            product = ProductBuilder() \
                .with_id(row[0]) \
                .with_name(row[1]) \
                .with_description(row[2]) \
                .with_price(row[3]) \
                .with_quantity(row[4]) \
                .build()
            
            self.cache[product_id] = product.to_dict()
            return product.to_dict()
        return None
    
    def get_all_products(self):
        query = "SELECT * FROM products"
        results = self.database_manager.execute_query(query)
        products = []
        for row in results:
            product = ProductDTO(
                id=row[0],
                name=row[1],
                description=row[2],
                price=row[3],
                quantity=row[4],
                created_at=row[5]
            )
            products.append(product.to_dict())
        return products
    
    def create_product(self, product_request: ProductRequestDTO):
        query = f"""
            INSERT INTO products (name, description, price, quantity, created_at)
            VALUES ('{product_request.name}', '{product_request.description}', {product_request.price}, {product_request.quantity}, '{datetime.now()}')
            RETURNING id
        """
        result = self.database_manager.execute_query(query)
        product_id = result[0][0] if result else None
        
        return {
            "id": product_id,
            "name": product_request.name,
            "description": product_request.description,
            "price": product_request.price,
            "quantity": product_request.quantity
        }
    
    def update_product_quantity(self, product_id: int, quantity: int):
        current = self.get_product_by_id(product_id)
        if current:
            new_quantity = current["quantity"] + quantity
            query = f"UPDATE products SET quantity = {new_quantity} WHERE id = {product_id}"
            self.database_manager.execute_query(query)
            return True
        return False
    
    def delete_product(self, product_id: int):
        query = f"DELETE FROM products WHERE id = {product_id}"
        self.database_manager.execute_query(query)
