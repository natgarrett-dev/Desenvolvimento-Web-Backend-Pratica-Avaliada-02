"""Exercício 2 - Operações CRUD básicas."""
from sqlalchemy import select
from sqlalchemy.orm import Session

from . import models, schemas

def create_product(db: Session, data: schemas.ProductCreate) -> models.Product:
    product = models.Product(**data.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def get_product(db: Session, product_id: int) -> models.Product | None:
    return db.get(models.Product, product_id)

def list_products(db: Session, skip: int = 0, limit: int = 100) -> list[models.Product]:
    stmt = select(models.Product).offset(skip).limit(limit)
    return list(db.scalars(stmt).all())

def update_product(db: Session, product_id: int, data: schemas.ProductUpdate) -> models.Product | None:
    product = db.get(models.Product, product_id)
    if product is None:
        return None
    for field, value in data.model_dump().items():
        setattr(product, field, value)
    db.commit()
    db.refresh(product)
    return product

def delete_product(db: Session, product_id: int) -> bool:
    product = db.get(models.Product, product_id)
    if product is None:
        return False
    db.delete(product)
    db.commit()
    return True

# --- usuários (Exercício 4) ---
def get_user_by_username(db: Session, username: str) -> models.User | None:
    return db.scalar(select(models.User).where(models.User.username == username))

def create_user(db: Session, username: str, hashed_password: str) -> models.User:
    user = models.User(username=username, hashed_password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user