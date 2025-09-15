from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

# Движок SQLAlchemy и фабрика сеансов
engine = create_engine(settings.DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# База для декларативных моделей
Base = declarative_base()


def get_db():
    """Зависимость для FastAPI: предоставление транзакционного сеанса БД."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
