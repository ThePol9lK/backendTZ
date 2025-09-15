import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db import Base, get_db
from app import models
from app.main import app

SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=engine
)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="session", autouse=True)
def create_test_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db_session():
    db = TestingSessionLocal()
    customer = models.Customer(name="Test Customer")
    db.add(customer)
    db.commit()
    db.refresh(customer)

    order = models.Order(customer_id=customer.id)
    db.add(order)
    db.commit()
    db.refresh(order)

    product = models.Product(name="Test Product", price=100, stock=10)
    db.add(product)
    db.commit()
    db.refresh(product)

    yield db, order.id, product.id

    db.rollback()
    db.close()


@pytest.fixture
def client(db_session):
    return TestClient(app)
