import uuid
from fastapi import Depends
from app.services.product_service import ProductService
from app.schemas.product_schema import ProductCreate, ProductUpdate

class ProductController:
    def __init__(self, product_service: ProductService = Depends()):
        self.product_service = product_service

    def list_products(self, skip: int, limit: int):
        return self.product_service.list_products(skip=skip, limit=limit)

    def create_product(self, product_in: ProductCreate):
        return self.product_service.create(product_in=product_in)

    def get_product(self, product_id: uuid.UUID):
        return self.product_service.get_product(product_id=product_id)

    def update_product(self, product_id: uuid.UUID, product_in: ProductUpdate):
        return self.product_service.update(product_id=product_id, product_in=product_in)

    def delete_product(self, product_id: uuid.UUID):
        return self.product_service.delete(product_id=product_id)

    def search_products(self, name: str):
        return self.product_service.search(name=name)
