from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies.auth import get_current_user
from app.models.product import Product
from app.models.user import User
from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate

router = APIRouter(prefix="/products", tags=["Products"])


# CREATE PRODUCT
@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(
    product_data: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    db_product = Product(**product_data.model_dump(), owner_id=current_user.id)

    try:
        db.add(db_product)
        db.commit()
        db.refresh(db_product)

    except Exception:
        db.rollback()
        raise

    return db_product


# GET ALL PRODUCTS OF LOGGED-IN USER
@router.get("/", response_model=list[ProductResponse])
def get_products(
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):

    statement = select(Product).where(Product.owner_id == current_user.id)

    return db.scalars(statement).all()


# GET PRODUCT BY ID
@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    statement = select(Product).where(
        Product.id == product_id, Product.owner_id == current_user.id
    )

    product = db.scalar(statement)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


# FULL PRODUCT UPDATE
@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_data: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    statement = select(Product).where(
        Product.id == product_id, Product.owner_id == current_user.id
    )

    product = db.scalar(statement)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    for field, value in product_data.model_dump().items():
        setattr(product, field, value)

    try:
        db.commit()
        db.refresh(product)

    except Exception:
        db.rollback()
        raise

    return product


# PARTIAL PRODUCT UPDATE
@router.patch("/{product_id}", response_model=ProductResponse)
def partial_update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    statement = select(Product).where(
        Product.id == product_id, Product.owner_id == current_user.id
    )

    product = db.scalar(statement)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    update_data = product_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(product, field, value)

    try:
        db.commit()
        db.refresh(product)

    except Exception:
        db.rollback()
        raise

    return product


# DELETE PRODUCT
@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    statement = select(Product).where(
        Product.id == product_id, Product.owner_id == current_user.id
    )

    product = db.scalar(statement)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

    return None
