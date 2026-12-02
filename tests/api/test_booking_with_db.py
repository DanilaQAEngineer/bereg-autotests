""" Тесты с проверкой API + БД: проверка синхронизации данных """
import pytest
import allure

from db.models import BookingCache


@allure.feature("Booking API + Database")
@allure.story("Синхронизация API и локальной БД")
@pytest.mark.api
@pytest.mark.db
class TestBookingWithDB:    # Этот класс - это контейнер для ассертов
    """Тесты проверки синхронизации публичного API и локальной БД."""

    def test_create_booking_synced_with_db(self, booking_api, auth_api, db_session):
        """
        Сценарий:
            1. Создаём бронирование методом POST: /booking
            2. Проверяем структуру ответа
            3. Сохраняем в локальную SQLite
            4. Проверяем созданное бронирование через GET /booking/{id}
            5. Проверяем созданное бронирование через SELECT в БД
            6. Удаляем из публичного API (teardown)
        """
        #   1. Создаём бронирование методом POST: /booking
        booking_data = {
            "firstname": "DBTest",
            "lastname": "User",
            "totalprice": 300,
            "depositpaid": False,
            "bookingdates": {
                "checkin": "2026-12-01",
                "checkout": "2026-12-10"
            },
            "additionalneeds": "WiFi"
        }
        response = booking_api.create_booking(booking_data)

        #    2. Проверяем структуру ответа (СНАЧАЛА ассерты!)
        assert 'bookingid' in response, "В ответе нет 'bookingid'"
        assert 'booking' in response, "В ответе нет 'booking'"
        booking_id = response['bookingid']  # Извлекаем атрибут "bookingid" из ответа

        booking = response["booking"]  # Извлекаем объект "booking" из ответа
        assert booking["firstname"] == "DBTest", 'Атрибут firstname != DBTest'
        assert booking["lastname"] == "User", 'Атрибут lastname != User'
        assert booking["totalprice"] == 300, 'Атрибут totalprice != 300'
        assert booking["depositpaid"] is False, 'Атрибут depositpaid != False'
        assert booking["bookingdates"]["checkin"] == "2026-12-01", 'Атрибут checkin != 2026-12-01'
        assert booking["bookingdates"]["checkout"] == "2026-12-10", 'Атрибут checkout != 2026-12-10'
        assert booking["additionalneeds"] == "WiFi", 'Атрибут additionalneeds != WiFi'

        #    3. Сохраняем в локальную БД
        booking_cache = BookingCache(
            id=booking_id,
            firstname=booking["firstname"],
            lastname=booking["lastname"],
            totalprice=booking["totalprice"],
            depositpaid=booking["depositpaid"],
            checkin=booking["bookingdates"]["checkin"],
            checkout=booking["bookingdates"]["checkout"],
            additionalneeds=booking.get("additionalneeds")
        )
        db_session.add(booking_cache)
        db_session.commit()
        db_session.refresh(booking_cache)

        #    4. Проверяем созданное бронирование через API (GET)
        api_booking = booking_api.get_booking(booking_id)
        assert api_booking["firstname"] == "DBTest", 'Атрибут firstname != DBTest'
        assert api_booking["lastname"] == "User", 'Атрибут lastname != User'
        assert api_booking["totalprice"] == 300, 'Атрибут totalprice != 300'
        assert api_booking["depositpaid"] is False, 'Атрибут depositpaid != False'
        assert api_booking["bookingdates"]["checkin"] == "2026-12-01", 'Атрибут checkin != 2026-12-01'
        assert api_booking["bookingdates"]["checkout"] == "2026-12-10", 'Атрибут checkout != 2026-12-10'
        assert api_booking["additionalneeds"] == "WiFi", 'Атрибут additionalneeds != WiFi'

        #    5. Проверяем созданное бронирование через БД (SELECT)
        db_booking = db_session.query(BookingCache).filter_by(id=booking_id).first()
        assert db_booking is not None, "Бронирование не найдено в БД"
        assert db_booking.firstname == "DBTest"
        assert db_booking.lastname == "User"
        assert db_booking.totalprice == 300
        assert db_booking.depositpaid is False
        assert db_booking.checkin == "2026-12-01"
        assert db_booking.checkout == "2026-12-10"
        assert db_booking.additionalneeds == "WiFi"
        assert db_booking.created_at is not None, "created_at не установлен"

        #    6. Teardown: удаляем созданное бронирование из публичного API
        token = auth_api.create_token("admin", "password123")
        booking_api.delete_booking(booking_id, token)


    def test_get_booking_synced_with_db(self, booking_api, created_booking, db_session):
        """
        Сценарий:
            1. Берём существующее бронирование из фикстуры
            2. Сохраняем его копию в локальную БД
            3. Получаем через API (GET) и сверяем с ожидаемыми данными
            4. Получаем через БД (SELECT) и сверяем с ожидаемыми данными
        """

        #    1. Берём существующее бронирование из фикстуры
        booking_id = created_booking["id"]
        expected_data = created_booking["data"]  # Данные из фикстуры (Jim Brown)

        #    2. Сохраняем в локальную БД
        booking_cache = BookingCache(
            id=booking_id,
            firstname=expected_data["firstname"],
            lastname=expected_data["lastname"],
            totalprice=expected_data["totalprice"],
            depositpaid=expected_data["depositpaid"],
            checkin=expected_data["bookingdates"]["checkin"],
            checkout=expected_data["bookingdates"]["checkout"],
            additionalneeds=expected_data.get("additionalneeds")
        )
        db_session.add(booking_cache)
        db_session.commit()

        #    3. Проверяем через API
        api_booking = booking_api.get_booking(booking_id)
        assert api_booking['firstname'] == expected_data['firstname']
        assert api_booking['lastname'] == expected_data['lastname']
        assert api_booking['totalprice'] == expected_data['totalprice']
        assert api_booking['depositpaid'] == expected_data['depositpaid']
        assert api_booking['bookingdates']['checkin'] == expected_data['bookingdates']['checkin']
        assert api_booking['bookingdates']['checkout'] == expected_data['bookingdates']['checkout']
        assert api_booking['additionalneeds'] == expected_data['additionalneeds']

        #    4. Проверяем через БД
        db_booking = db_session.query(BookingCache).filter_by(id=booking_id).first()
        assert db_booking is not None, "Бронирование не найдено в БД"
        assert db_booking.firstname == expected_data["firstname"]
        assert db_booking.lastname == expected_data['lastname']
        assert db_booking.totalprice == expected_data['totalprice']
        assert db_booking.depositpaid == expected_data['depositpaid']
        assert db_booking.checkin == expected_data['bookingdates']['checkin']
        assert db_booking.checkout == expected_data['bookingdates']['checkout']
        assert db_booking.additionalneeds == expected_data['additionalneeds']


    # def test_update_booking_reflected_in_db(self, booking_in_db, booking_api, auth_api, db_session):
    #     """
    #     Проверить, что обновление через API отражается в локальной БД после синхронизации.
    #
    #     Сценарий:
    #         1. Создаём бронирование (через фикстуру booking_in_db)
    #         2. Обновляем через публичный API (PATCH)
    #         3. Синхронизируем изменения в локальную БД
    #         4. Проверяем через БД (SELECT)
    #     """
    #     booking_id = booking_in_db.id
    #
    #     # 2. Обновляем через публичный API
    #     token = auth_api.create_token("admin", "password123")
    #     update_data = {
    #         "firstname": "UpdatedName"
    #     }
    #     booking_api.partial_update_booking(booking_id, token, update_data)
    #
    #     # 3. Синхронизируем изменения в локальную БД
    #     booking_in_db.firstname = "UpdatedName"
    #     db_session.commit()
    #     db_session.refresh(booking_in_db)
    #
    #     # 4. Проверяем через локальную БД
    #     db_booking = db_session.query(BookingCache).filter_by(id=booking_id).first()
    #     assert db_booking.firstname == "UpdatedName"
    #     assert db_booking.lastname == "Jim"  # Остальные поля не изменились
    #     assert db_booking.totalprice == 111
    #
    # def test_delete_booking_removed_from_db(self, booking_in_db, booking_api, auth_api, db_session):
    #     """
    #     Проверить, что удаление через API синхронизируется с локальной БД.
    #
    #     Сценарий:
    #         1. Создаём бронирование (через фикстуру booking_in_db)
    #         2. Удаляем через публичный API (DELETE)
    #         3. Удаляем из локальной БД
    #         4. Проверяем, что записи нет ни в API, ни в БД
    #     """
    #     booking_id = booking_in_db.id
    #
    #     # 2. Удаляем через публичный API
    #     token = auth_api.create_token("admin", "password123")
    #     booking_api.delete_booking(booking_id, token)
    #
    #     # 3. Удаляем из локальной БД
    #     db_session.query(BookingCache).filter_by(id=booking_id).delete()
    #     db_session.commit()
    #
    #     # 4. Проверяем через публичный API (ожидаем 404)
    #     import requests
    #     response = requests.get(f"{booking_api.base_url}/booking/{booking_id}")
    #     assert response.status_code == 404, "Бронирование должно было исчезнуть из публичного API"
    #
    #     # 5. Проверяем через локальную БД
    #     db_booking = db_session.query(BookingCache).filter_by(id=booking_id).first()
    #     assert db_booking is None, "Бронирование должно было быть удалено из локальной БД"
    #
    # def test_query_bookings_by_filter(self, db_session):
    #     """
    #     Проверить фильтрацию бронирований в локальной БД через ORM-запросы.
    #
    #     Сценарий:
    #         1. Создаём несколько бронирований в локальной БД
    #         2. Делаем SELECT с фильтром
    #         3. Проверяем результаты
    #     """
    #     # 1. Создаём тестовые данные
    #     test_data = [
    #         {"id": 9001, "firstname": "Alice", "lastname": "Smith", "totalprice": 100, "depositpaid": True,
    #          "checkin": "2026-12-01", "checkout": "2026-12-10"},
    #         {"id": 9002, "firstname": "Bob", "lastname": "Jones", "totalprice": 200, "depositpaid": False,
    #          "checkin": "2026-12-05", "checkout": "2026-12-15"},
    #         {"id": 9003, "firstname": "Alice", "lastname": "Brown", "totalprice": 300, "depositpaid": True,
    #          "checkin": "2026-12-01", "checkout": "2026-12-20"},
    #     ]
    #
    #     for data in test_data:
    #         booking = BookingCache(**data)
    #         db_session.add(booking)
    #     db_session.commit()
    #
    #     # 2. Фильтруем по firstname = "Alice"
    #     alice_bookings = db_session.query(BookingCache).filter_by(firstname="Alice").all()
    #
    #     # 3. Проверяем
    #     assert len(alice_bookings) == 2, f"Ожидали 2 бронирования для Alice, получили {len(alice_bookings)}"
    #     assert all(b.firstname == "Alice" for b in alice_bookings)
    #
    #     # Фильтруем по totalprice > 150
    #     expensive_bookings = db_session.query(BookingCache).filter(BookingCache.totalprice > 150).all()
    #     assert len(expensive_bookings) == 2
    #     assert all(b.totalprice > 150 for b in expensive_bookings)
    #
    #     # Teardown: удаляем тестовые данные
    #     for data in test_data:
    #         db_session.query(BookingCache).filter_by(id=data["id"]).delete()
    #     db_session.commit()
