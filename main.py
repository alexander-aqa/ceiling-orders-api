from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import uuid

app = FastAPI(title="Натяжные потолки API")

# Модели данных
class OrderCreate(BaseModel):
    client_name: str
    room_width: float
    room_length: float
    ceiling_type: str = "матовый"

class OrderResponse(BaseModel):
    order_id: str
    client_name: str
    area: float
    price: float
    status: str

# Временное хранилище
orders_db: List[dict] = []

# Эндпоинты
@app.get("/")
def root():
    return {"message": "Сервер работает! Пет-проект запущен."}

@app.get("/health")
def health():
    return {"status": "ok", "message": "API жив и здоров"}

@app.get("/ping")
def ping():
    return {"ping": "pong"}

@app.get("/info")
def info():
    return {"name": "Натяжные потолки API", "version": "1.0"}

@app.post("/orders", response_model=OrderResponse)
def create_order(order: OrderCreate):
    # Валидация входных данных
    if not order.client_name or not order.client_name.strip():
        raise HTTPException(status_code=400, detail="Имя клиента не может быть пустым")
    if order.room_width <= 0:
        raise HTTPException(status_code=400, detail="Ширина должна быть больше 0")
    if order.room_length <= 0:
        raise HTTPException(status_code=400, detail="Длина должна быть больше 0")
    
    # Логика расчёта
    area = order.room_width * order.room_length
    price = area * 1000  # 1000 руб. за кв. м.
    
    # Создание заказа
    new_order = {
        "order_id": str(uuid.uuid4()),
        "client_name": order.client_name,
        "area": area,
        "price": price,
        "status": "создан"
    }
    orders_db.append(new_order)
    return new_order

@app.get("/orders")
def list_orders():
    return orders_db