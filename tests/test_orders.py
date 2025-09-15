from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_add_item_to_order_success(db_session):
    db, order_id, product_id = db_session
    response = client.post(
        f"/orders/{order_id}/items",
        json={"product_id": product_id, "quantity": 5}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["order_id"] == order_id
    assert data["product_id"] == product_id
    assert data["quantity"] == 5
    assert data["remaining_stock"] == 5  # 10 - 5


def test_add_item_to_order_insufficient_stock(db_session):
    db, order_id, product_id = db_session
    response = client.post(
        f"/orders/{order_id}/items",
        json={"product_id": product_id, "quantity": 20}
    )
    assert response.status_code == 409
    assert response.json()["detail"].startswith("Not enough stock")


def test_add_item_to_nonexistent_order(db_session):
    db, _, product_id = db_session
    response = client.post(
        f"/orders/999/items",
        json={"product_id": product_id, "quantity": 1}
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Order not found"


def test_add_nonexistent_product(db_session):
    db, order_id, _ = db_session
    response = client.post(
        f"/orders/{order_id}/items",
        json={"product_id": 999, "quantity": 1}
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"
