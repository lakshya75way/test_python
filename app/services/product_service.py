import uuid
from typing import List, Optional
from fastapi import HTTPException, status, Depends
from app.repositories.product_repo import ProductRepository
from app.schemas.product_schema import ProductCreate, ProductUpdate

class ProductService:
    def __init__(self, product_repo: ProductRepository = Depends()):
        self.product_repo = product_repo

    def list_products(self, skip: int = 0, limit: int = 100):
        return self.product_repo.get_multi(skip=skip, limit=limit)

    def create(self, product_in: ProductCreate):
        return self.product_repo.create(product_in=product_in)

    def get_product(self, product_id: uuid.UUID):
        product = self.product_repo.get_by_id(product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )
        return product

    def update(self, product_id: uuid.UUID, product_in: ProductUpdate):
        product = self.get_product(product_id)
        return self.product_repo.update(db_obj=product, product_in=product_in)

    def delete(self, product_id: uuid.UUID):
        self.get_product(product_id)
        return self.product_repo.delete(product_id)

    def search(self, name: str):
        return self.product_repo.search(name=name)
