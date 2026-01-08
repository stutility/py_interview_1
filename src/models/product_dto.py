from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AbstractProductDTO:
    def __init__(self):
        self.id = None
        self.name = None
        self.price = None
    
    def get_id(self):
        return self.id
    
    def set_id(self, id):
        self.id = id
    
    def get_name(self):
        return self.name
    
    def set_name(self, name):
        self.name = name
    
    def get_price(self):
        return self.price
    
    def set_price(self, price):
        self.price = price


class ProductDTO(AbstractProductDTO):
    def __init__(self, id=None, name=None, description=None, price=None, quantity=None, created_at=None):
        super().__init__()
        self.id = id
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity
        self.created_at = created_at
    
    def get_description(self):
        return self.description
    
    def set_description(self, description):
        self.description = description
    
    def get_quantity(self):
        return self.quantity
    
    def set_quantity(self, quantity):
        self.quantity = quantity
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.price,
            "quantity": self.quantity,
            "created_at": self.created_at
        }


class ProductRequestDTO(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    quantity: int


class ProductResponseDTO(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: float
    quantity: int
    created_at: Optional[datetime] = None


class ProductBuilder:
    def __init__(self):
        self.product = ProductDTO()
    
    def with_id(self, id):
        self.product.set_id(id)
        return self
    
    def with_name(self, name):
        self.product.set_name(name)
        return self
    
    def with_description(self, description):
        self.product.set_description(description)
        return self
    
    def with_price(self, price):
        self.product.set_price(price)
        return self
    
    def with_quantity(self, quantity):
        self.product.set_quantity(quantity)
        return self
    
    def build(self):
        return self.product
