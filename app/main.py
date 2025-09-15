from fastapi import FastAPI
from app.api import orders

app = FastAPI(title="Orders API")
app.include_router(orders.router)


if __name__ == "__main__":
    from app.db import Base, engine
    Base.metadata.create_all(bind=engine)
