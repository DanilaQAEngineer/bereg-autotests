# Специфичные для API фикстуры
# // уточнить у QWENа, надо ли их за пределы папки выносить, куда-нибудь в фикстуры???


import pytest


from config.settings import settings
from api.booking_api import BookingAPI
from api.auth_api import AuthAPI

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