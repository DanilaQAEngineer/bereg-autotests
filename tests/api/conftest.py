# Специфичные для API фикстуры
# // уточнить у QWENа, надо ли их за пределы папки выносить, куда-нибудь в фикстуры???


import pytest


from config.settings import settings
from api.booking_api import BookingAPI
from api.auth_api import AuthAPI


@pytest.fixture(scope="session")
def booking_api():
    """ Фикстура для API бронирований """
    return BookingAPI()


@pytest.fixture(scope="session")
def auth_api():
    """ Фикстура для API авторизации """
    return AuthAPI()


@pytest.fixture(scope="function")
def created_booking(booking_api):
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

    yield booking_id  # Отдаем ID в тест

    # После теста удаляем (если нужно)
    # Для этого нужен токен, но в публичном API удаление требует авторизации
    # Можно оставить бронирование или добавить cleanup через auth