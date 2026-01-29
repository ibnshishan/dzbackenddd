from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import crud
from schemas import OrderCreate

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/users/")
def create_user(email: str, username: str, db: Session = Depends(get_db)):
    return crud.create_user(db, email, username)

@app.get("/users/")
def read_users(db: Session = Depends(get_db)):
    return crud.get_users(db)

@app.get("/users/{user_id}")
def read_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/products/")
def create_product(name: str, price: float, description: str = None, is_available: bool = True, db: Session = Depends(get_db)):
    return crud.create_product(db, name, price, description, is_available)

@app.get("/products/")
def read_products(available: bool = None, db: Session = Depends(get_db)):
    return crud.get_products(db, available)

@app.get("/products/{product_id}")
def read_product(product_id: int, db: Session = Depends(get_db)):
    product = crud.get_product_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.post("/orders/")
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_order(db, order.user_id, order.items)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/users/{user_id}/orders/")
def read_user_orders(user_id: int, db: Session = Depends(get_db)):
    return crud.get_orders_by_user(db, user_id)

@app.get("/orders/{order_id}")
def read_order(order_id: int, db: Session = Depends(get_db)):
    order = crud.get_order_by_id(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order