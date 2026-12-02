""" Фикстуры для API-тестов и БД """


import pytest


from config.settings import settings
from api.auth_api import AuthAPI
from api.booking_api import BookingAPI
from db.database import engine, SessionLocal, Base, init_db
from db.models import BookingCache


# ============================================================================
#    API-ФИКСТУРЫ
# ============================================================================
@pytest.fixture(scope="session")
def booking_api():
    """ Фикстура для API бронирований """
    client = BookingAPI()
    yield client
    client.close()


@pytest.fixture(scope="session")
def auth_api():
    """ Фикстура для API авторизации """
    client = AuthAPI()
    yield client
    client.close()


@pytest.fixture(scope="function")
def created_booking(booking_api, auth_api):
    """
    Фикстура жизненного цикла бронирования:
        1. Создаёт в боевой БД
        2. Отдаёт ID и токен тесту
        3. Удаляет из боевой БД после теста
    """

    # Данные для создания
    booking_data = {
        "firstname": "Jim",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-01",
            "checkout": "2026-12-15"
        },
        "additionalneeds": "Breakfast"
    }

    # Создаем бронирование
    response = booking_api.create_booking(booking_data)
    booking_id = response["bookingid"]
    token = auth_api.create_token("admin", "password123")

    yield {"id": booking_id, "token": token, "data": response["booking"]}

    # Teardown: удаляем из боевой БД
    try:
        booking_api.delete_booking(booking_id, token)
    except Exception as e:
        print(f"\n⚠️ Не удалось удалить бронирование #{booking_id}: {e}")

# ============================================================================
#    БД-ФИКСТУРЫ
# ============================================================================
@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    """ Инициализирует БД перед всеми тестами и очищает после """

    init_db()  # Создаём таблицы
    yield
    # Опционально: можно удалить файл test_bookings.db после всех тестов
    # import os
    # if os.path.exists("test_bookings.db"):
    #     os.remove("test_bookings.db")


@pytest.fixture
def db_session():
    """
        Сессия БД для каждого теста.
        После теста — откатывает все изменения (изоляция!).
    """

    connection = engine.connect()
    transaction = connection.begin()
    session = SessionLocal(bind=connection)

    yield session

    # Откатываем транзакцию — все данные теста удаляются!
    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture
def booking_in_db(db_session, created_booking):
    """
        Фикстура: создаёт бронирование в публичном API И сохраняет в локальную БД.
        Используется для тестов с проверкой синхронизации.
    """

    # Создаём запись в локальной БД
    booking_cache = BookingCache(
        id=created_booking["id"],
        firstname=created_booking["data"]["firstname"],
        lastname=created_booking["data"]["lastname"],
        totalprice=created_booking["data"]["totalprice"],
        depositpaid=created_booking["data"]["depositpaid"],
        checkin=created_booking["data"]["bookingdates"]["checkin"],
        checkout=created_booking["data"]["bookingdates"]["checkout"],
        additionalneeds=created_booking["data"].get("additionalneeds")
    )
    db_session.add(booking_cache)
    db_session.commit()
    db_session.refresh(booking_cache)

    yield booking_cache

    # Teardown: удаляем из локальной БД (хотя транзакция откатится сама)
    db_session.query(BookingCache).filter_by(id=created_booking["id"]).delete()
    db_session.commit()
