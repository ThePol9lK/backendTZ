from pydantic import BaseModel, conint
from typing import Optional


class AddItemRequest(BaseModel):
    """Схема добавления товара"""
    product_id: int
    quantity: conint(gt=0)


class OrderItemResponse(BaseModel):
    """Схема после добавления/обновления позиции заказа"""
    order_id: int
    product_id: int
    quantity: int
    remaining_stock: int


class CustomerBase(BaseModel):
    """Базовая схема клиента"""
    name: str
    address: Optional[str] = None


class CustomerCreate(CustomerBase):
    """Схема создания клиента"""
    pass


class Customer(CustomerBase):
    """Схема клиента"""
    id: int

    class Config:
        orm_mode = True
