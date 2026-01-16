import uuid
from typing import List
from fastapi import APIRouter, Depends, Query, status
from app.api.v1.controllers.product_controller import ProductController
from app.schemas.product_schema import ProductCreate, ProductUpdate, ProductRead
from app.api.v1 import deps
from app.models.user_model import User

router = APIRouter()

@router.get("/", response_model=List[ProductRead])
def read_products(
    skip: int = 0, 
    limit: int = 100, 
    product_controller: ProductController = Depends()
):

    return product_controller.list_products(skip=skip, limit=limit)

@router.post("/", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
def create_product(
    product_in: ProductCreate,
    current_user: User = Depends(deps.get_current_user),
    product_controller: ProductController = Depends(),
):

    return product_controller.create_product(product_in=product_in)

@router.get("/{id}", response_model=ProductRead)
def read_product(
    id: uuid.UUID, 
    product_controller: ProductController = Depends()
):

    return product_controller.get_product(product_id=id)

@router.put("/{id}", response_model=ProductRead)
def update_product(
    id: uuid.UUID,
    product_in: ProductUpdate,
    current_user: User = Depends(deps.get_current_user),
    product_controller: ProductController = Depends(),
):

    return product_controller.update_product(product_id=id, product_in=product_in)

@router.delete("/{id}", response_model=ProductRead)
def delete_product(
    id: uuid.UUID,
    current_user: User = Depends(deps.get_current_user),
    product_controller: ProductController = Depends(),
):

    return product_controller.delete_product(product_id=id)

@router.get("/search/", response_model=List[ProductRead])
def search_products(
    name: str = Query(..., min_length=1), 
    product_controller: ProductController = Depends()
):

    return product_controller.search_products(name=name)
