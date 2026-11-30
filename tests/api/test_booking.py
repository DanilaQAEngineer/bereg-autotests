import allure
import pytest

from api.auth_api import AuthAPI
from api.booking_api import BookingAPI


@allure.feature("Booking API")
@allure.story("Создание нового бронирования = POST: /booking")
@pytest.mark.api
def test_create_booking(booking_api):
    """ Проверить успешное создание бронирования """

    booking_data = {
        "firstname": "Danila",
        "lastname": "QA",
        "totalprice": 500,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-01",
            "checkout": "2026-12-10"
        },
        "additionalneeds": "WiFi"
    }

    response = booking_api.create_booking(booking_data)#; print(response)

    # Проверяем структуру ответа
    assert "bookingid" in response, "В ответе нет bookingid"
    assert "booking" in response, "В ответе нет booking"

    booking = response["booking"]
    assert booking["firstname"] == "Danila"
    assert booking["lastname"] == "QA"
    assert booking["totalprice"] == 500
    assert booking["depositpaid"] is True
    assert booking["bookingdates"]["checkin"] == "2026-12-01"
    assert booking["bookingdates"]["checkout"] == "2026-12-10"
    assert booking["additionalneeds"] == "WiFi"

    # Teardown: удаляем созданное бронирование после прогона теста
    token = booking_api.create_token("admin", "password123")
    booking_api.delete_booking(response["bookingid"], token)


@allure.feature("Booking API")
@allure.story("Получение бронирования по ID = GET: /booking/{bookingId}")
@pytest.mark.api
def test_get_booking_by_id(booking_api, created_booking):
    """ Проверить получение бронирования по существующему ID """

    # #    Предварительный шаг: Создать новое бронирование
    # booking_data = {
    #     "firstname": "Test",
    #     "lastname": "User",
    #     "totalprice": 100,
    #     "depositpaid": False,
    #     "bookingdates": {
    #         "checkin": "2026-11-01",
    #         "checkout": "2026-11-05"
    #     }
    # }
    # created = booking_api.create_booking(booking_data)
    booking_id = created_booking["id"]

    #    Получаем по ID
    booking = booking_api.get_booking(booking_id)

    # Проверяем
    assert booking["firstname"] == "Test"
    assert booking["lastname"] == "User"
    assert booking["totalprice"] == 100
    # Teardown вызываается автоматически через фикстуру "created_booking"


@allure.feature("Booking API")
@allure.story("Фильтрация бронирований")
@pytest.mark.api
def test_get_booking_ids_with_filters(booking_api):
    """ Проверить фильтрацию списка бронирований по датам """

    params = {
        "checkin": "2026-12-01",
        "checkout": "2026-12-10"
    }

    booking_ids = booking_api.get_booking_ids(params)

    # Проверяем, что вернулся список
    assert isinstance(booking_ids, list), "Ожидали список ID"
    # API может вернуть пустой список, если нет бронирований на эти даты
    # Это нормально, главное что запрос успешен


@allure.feature("Booking API")
@allure.story("Авторизация = POST: /auth")
@pytest.mark.parametrize(
    'username, password',
    [
        ('admin', 'password123')  # В restful-booker стандартные креды: admin/password123
    ]
)
@pytest.mark.api
def test_create_token(auth_api, username, password):
    """ Проверить создание токена авторизации """

    token = auth_api.create_token(username, password)

    assert token is not None, "Токен не создан"
    assert len(token) > 0, "Токен пустой"
    assert isinstance(token, str), "Токен должен быть строкой"


@allure.feature("Booking API")
@allure.story("Обновление бронирования")
@pytest.mark.parametrize(
    'username, password',
    [
        ('admin', 'password123')  # В restful-booker стандартные креды: admin/password123
    ]
)
@pytest.mark.api
def test_partial_update_booking(booking_api, created_booking):
    """ Проверить частичное обновление бронирования через PATCH """
    booking_id = created_booking["id"]
    token = created_booking["token"]

    # #    Предварительный шаг: Создать новое бронирование
    # booking_data = {
    #     "firstname": "Original",
    #     "lastname": "Name",
    #     "totalprice": 100,
    #     "depositpaid": True,
    #     "bookingdates": {
    #         "checkin": "2026-12-01",
    #         "checkout": "2026-12-10"
    #     }
    # }
    # created = booking_api.create_booking(booking_data); print(created)
    # booking_id = created["bookingid"]
    #
    # #    Получаем токен
    # token = auth_api.create_token(username, password)

    #    Обновляем только firstname
    update_data = {"firstname": "newName"}
    updated = booking_api.partial_update_booking(booking_id, token, update_data)

    #    Проверяем
    assert updated["firstname"] == "newName"
    #    Остальные поля должны остаться без изменений
    assert updated["lastname"] == "Name"
    assert updated["totalprice"] == 100
    # Teardown вызываается автоматически через фикстуру "created_booking"