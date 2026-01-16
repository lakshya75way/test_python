import uuid
from typing import List, Optional
from fastapi import Depends
from sqlmodel import Session, select
from app.db.session import get_db
from app.models.product_model import Product
from app.schemas.product_schema import ProductCreate, ProductUpdate

class ProductRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def get_by_id(self, product_id: uuid.UUID) -> Optional[Product]:
        return self.db.get(Product, product_id)

    def get_multi(self, skip: int = 0, limit: int = 100) -> List[Product]:
        return self.db.exec(select(Product).offset(skip).limit(limit)).all()

    def create(self, product_in: ProductCreate) -> Product:
        db_obj = Product.model_validate(product_in.model_dump())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def update(self, db_obj: Product, product_in: ProductUpdate) -> Product:
        obj_data = product_in.model_dump(exclude_unset=True)
        for field, value in obj_data.items():
            setattr(db_obj, field, value)
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def delete(self, product_id: uuid.UUID) -> Optional[Product]:
        product = self.get_by_id(product_id)
        if product:
            self.db.delete(product)
            self.db.commit()
        return product

    def search(self, name: str) -> List[Product]:
        return self.db.exec(select(Product).where(Product.name.contains(name))).all()
