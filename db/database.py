""" Подключение к локальной SQLite-базе для тестов """
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# SQLite хранится в файле test_bookings.db в корне проекта
DATABASE_URL = "sqlite:///./test_bookings.db"

# Создаём движок БД
engine = create_engine(
    DATABASE_URL,
    echo=False,
    connect_args=
    {
        "check_same_thread": False
    }
)

# Фабрика сессий
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Базовый класс для ORM-моделей
class Base(DeclarativeBase):
    pass


def init_db():
    """ Создаёт все таблицы, если их нет """
    Base.metadata.create_all(bind=engine)


def get_session():
    """ Возвращает новую сессию БД """
    return SessionLocal()
