from sqlalchemy.orm import Session
from app.models import Product
from app.schemas import ProductCreate, ProductUpdate


class ProductCRUD:
    """CRUD operations for Product model"""

    @staticmethod
    def get_product(db: Session, product_id: int):
        """Get a single product by ID"""
        return db.query(Product).filter(Product.id == product_id).first()

    @staticmethod
    def get_products(db: Session, skip: int = 0, limit: int = 10):
        """Get all products with pagination"""
        return db.query(Product).offset(skip).limit(limit).all()

    @staticmethod
    def create_product(db: Session, product: ProductCreate):
        """Create a new product"""
        db_product = Product(
            name=product.name,
            description=product.description,
            price=product.price,
            quantity=product.quantity,
        )
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def update_product(db: Session, product_id: int, product: ProductUpdate):
        """Update a product"""
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if db_product:
            update_data = product.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(db_product, key, value)
            db.commit()
            db.refresh(db_product)
        return db_product

    @staticmethod
    def delete_product(db: Session, product_id: int):
        """Delete a product"""
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if db_product:
            db.delete(db_product)
            db.commit()
        return db_product

    @staticmethod
    def get_products_by_name(db: Session, name: str):
        """Search products by name"""
        return db.query(Product).filter(Product.name.ilike(f"%{name}%")).all()
