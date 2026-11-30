# Фикстуры для БД


#    4) Пишем тест для проверки БД:
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from app.main import app
from httpx import AsyncClient, ASGITransport

# Тестовая БД (отдельная, чтобы не ломать основную)
TEST_DATABASE_URL = "postgresql://app_user:app_password@localhost:5433/bereg_app_test"
test_engine = create_engine(TEST_DATABASE_URL)
TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    """Создаём тестовую БД перед всеми тестами."""

    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def db_session():
    """Сессия БД для каждого теста (с откатом)."""

    connection = test_engine.connect()
    transaction = connection.begin()
    session = TestSessionLocal(bind=connection)

    yield session

    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture
def client(db_session):
    """HTTP-клиент для тестирования FastAPI."""

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()
