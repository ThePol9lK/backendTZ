from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException
from app import models, schemas


def add_product_to_order(db: Session, order_id: int, body: schemas.AddItemRequest) -> schemas.OrderItemResponse:
    """
    Добавление товара в заказ.
    Если товар есть, увеличивает его количество.
    Если товара недостаточно, выдает ошибку 409.
    """
    order = db.get(models.Order, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    product = db.execute(
        select(models.Product).where(models.Product.id == body.product_id).with_for_update()
    ).scalars().first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.stock < body.quantity:
        raise HTTPException(status_code=409, detail=f"Not enough stock (available={product.stock})")

    item = db.execute(
        select(models.OrderItem).where(
            models.OrderItem.order_id == order_id,
            models.OrderItem.product_id == body.product_id
        ).with_for_update()
    ).scalars().first()

    if item:
        item.quantity += body.quantity
    else:
        item = models.OrderItem(
            order_id=order_id,
            product_id=body.product_id,
            quantity=body.quantity,
            price=product.price
        )
        db.add(item)

    product.stock -= body.quantity
    db.commit()
    db.refresh(item)

    return schemas.OrderItemResponse(
        order_id=order_id,
        product_id=body.product_id,
        quantity=item.quantity,
        remaining_stock=product.stock,
    )
