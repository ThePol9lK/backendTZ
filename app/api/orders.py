from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session
from app import schemas, crud
from app.db import get_db

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/{order_id}/items", response_model=schemas.OrderItemResponse)
def add_item_to_order(
        order_id: int = Path(..., gt=0),
        body: schemas.AddItemRequest = None,
        db: Session = Depends(get_db),
):
    """
    Добавление товара в заказ по ID.

    - Если товар уже в заказе > увеличивает его количество.
    - Если недостаточно товара > вернет ошибку 409.
    - Возвращает обновлённый товар в заказе и остаток на складе.
    """
    return crud.add_product_to_order(db, order_id, body)
