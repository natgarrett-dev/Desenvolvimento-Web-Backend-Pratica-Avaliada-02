"""Exercício 2 - Configuração do SQLAlchemy com SQLite e gerenciamento de sessão."""
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./products.db"

# check_same_thread=False é necessário no SQLite porque o FastAPI
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

class Base(DeclarativeBase):
    pass

def get_db():
    """Dependência: abre uma sessão por requisição e SEMPRE a fecha."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
