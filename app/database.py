import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Получаем строку подключения из переменных окружения
DATABASE_URL = os.getenv("DATABASE_URL")

# Если на Render (есть DATABASE_URL), добавляем sslmode
if DATABASE_URL and "sslmode" not in DATABASE_URL:
    DATABASE_URL += "?sslmode=require"

# Если локально (для разработки)
if not DATABASE_URL:
    DATABASE_URL = "postgresql://postgres:1@localhost:5432/seagame"

# Создаем движок с параметрами для Render Free
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,  # Проверяет соединение перед использованием
    pool_recycle=300,    # Переподключается каждые 5 минут (Render база засыпает)
    echo=False           # Для дебага можно поставить True
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()