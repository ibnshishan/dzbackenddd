from sqlalchemy.orm import Session
from sqlalchemy import select
from models import User, Product, Order
from schemas import OrderItemCreate

def create_user(db: Session, email: str, username: str):
    new_user = User(email=email, username=username)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_users(db: Session):
    result = db.execute(select(User))
    return result.scalars().all()

def get_user_by_id(db: Session, user_id: int):
    result = db.execute(select(User).where(User.id == user_id))
    return result.scalar()

def create_product(db: Session, name: str, price: float, description: str = None, is_available: bool = True):
    new_product = Product(name=name, price=price, description=description, is_available=is_available)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def get_products(db: Session, available: bool = None):
    query = select(Product)
    if available is not None:
        query = query.where(Product.is_available == available)
    result = db.execute(query)
    return result.scalars().all()

def get_product_by_id(db: Session, product_id: int):
    result = db.execute(select(Product).where(Product.id == product_id))
    return result.scalar()

def create_order(db: Session, user_id: int, items: list[OrderItemCreate]):
    user = db.execute(select(User).where(User.id == user_id)).scalar()
    if not user:
        raise ValueError("User not found")

    if not items:
        raise ValueError("Order must contain at least one item")

    total_price = 0
    for item in items:
        if item.quantity < 1:
            raise ValueError("Quantity must be at least 1")

        product = db.execute(select(Product).where(Product.id == item.product_id)).scalar()
        if not product or not product.is_available:
            raise ValueError(f"Product with ID {item.product_id} is not available")

        total_price += product.price * item.quantity

    new_order = Order(user_id=user_id, status="new", total_price=total_price)
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order

def get_orders_by_user(db: Session, user_id: int):
    result = db.execute(select(Order).where(Order.user_id == user_id))
    return result.scalars().all()

def get_order_by_id(db: Session, order_id: int):
    result = db.execute(select(Order).where(Order.id == order_id))
    return result.scalar()