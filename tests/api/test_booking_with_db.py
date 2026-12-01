""" Тесты с проверкой API + БД: проверка синхронизации данных """
import pytest
import allure
from db.models import BookingCache


@allure.feature("Booking API + Database")
@allure.story("Синхронизация API и локальной БД")
@pytest.mark.api
@pytest.mark.db
class TestBookingWithDB:
    """Тесты проверки синхронизации публичного API и локальной БД."""

    def test_create_booking_synced_with_db(self, booking_api, auth_api, db_session):
        """
        Проверить, что создание бронирования через API синхронизируется с локальной БД.

        Сценарий:
        1. Создаём бронирование через публичный API
        2. Сохраняем в локальную SQLite
        3. Проверяем через API (GET)
        4. Проверяем через БД (SELECT)
        """
        # 1. Создаём через публичный API
        payload = {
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
        response = booking_api.create_booking(payload)
        booking_id = response["bookingid"]

        try:
            # 2. Сохраняем в локальную БД (имитация синхронизации)
            booking_cache = BookingCache(
                id=booking_id,
                firstname="DBTest",
                lastname="User",
                totalprice=300,
                depositpaid=False,
                checkin="2026-12-01",
                checkout="2026-12-10",
                additionalneeds="WiFi"
            )
            db_session.add(booking_cache)
            db_session.commit()
            db_session.refresh(booking_cache)

            # 3. Проверяем через публичный API
            api_booking = booking_api.get_booking(booking_id)
            assert api_booking["firstname"] == "DBTest"
            assert api_booking["totalprice"] == 300

            # 4. Проверяем через локальную БД (SELECT)
            db_booking = db_session.query(BookingCache).filter_by(id=booking_id).first()
            assert db_booking is not None, "Бронирование не найдено в локальной БД"
            assert db_booking.firstname == "DBTest"
            assert db_booking.lastname == "User"
            assert db_booking.totalprice == 300
            assert db_booking.depositpaid is False
            assert db_booking.checkin == "2026-12-01"
            assert db_booking.checkout == "2026-12-10"
            assert db_booking.additionalneeds == "WiFi"
            assert db_booking.created_at is not None, "created_at не был установлен"
        finally:
            # Teardown: удаляем из публичного API
            token = auth_api.create_token("admin", "password123")
            booking_api.delete_booking(booking_id, token)

            # Удаляем из локальной БД
            db_session.query(BookingCache).filter_by(id=booking_id).delete()
            db_session.commit()

    def test_update_booking_reflected_in_db(self, booking_in_db, booking_api, auth_api, db_session):
        """
        Проверить, что обновление через API отражается в локальной БД после синхронизации.

        Сценарий:
            1. Создаём бронирование (через фикстуру booking_in_db)
            2. Обновляем через публичный API (PATCH)
            3. Синхронизируем изменения в локальную БД
            4. Проверяем через БД (SELECT)
        """
        booking_id = booking_in_db.id

        # 2. Обновляем через публичный API
        token = auth_api.create_token("admin", "password123")
        update_data = {"firstname": "UpdatedName"}
        booking_api.partial_update_booking(booking_id, token, update_data)

        # 3. Синхронизируем изменения в локальную БД
        booking_in_db.firstname = "UpdatedName"
        db_session.commit()
        db_session.refresh(booking_in_db)

        # 4. Проверяем через локальную БД
        db_booking = db_session.query(BookingCache).filter_by(id=booking_id).first()
        assert db_booking.firstname == "UpdatedName"
        assert db_booking.lastname == "Jim"  # Остальные поля не изменились
        assert db_booking.totalprice == 111

    def test_delete_booking_removed_from_db(self, booking_in_db, booking_api, auth_api, db_session):
        """
        Проверить, что удаление через API синхронизируется с локальной БД.

        Сценарий:
            1. Создаём бронирование (через фикстуру booking_in_db)
            2. Удаляем через публичный API (DELETE)
            3. Удаляем из локальной БД
            4. Проверяем, что записи нет ни в API, ни в БД
        """
        booking_id = booking_in_db.id

        # 2. Удаляем через публичный API
        token = auth_api.create_token("admin", "password123")
        booking_api.delete_booking(booking_id, token)

        # 3. Удаляем из локальной БД
        db_session.query(BookingCache).filter_by(id=booking_id).delete()
        db_session.commit()

        # 4. Проверяем через публичный API (ожидаем 404)
        import requests
        response = requests.get(f"{booking_api.base_url}/booking/{booking_id}")
        assert response.status_code == 404, "Бронирование должно было исчезнуть из публичного API"

        # 5. Проверяем через локальную БД
        db_booking = db_session.query(BookingCache).filter_by(id=booking_id).first()
        assert db_booking is None, "Бронирование должно было быть удалено из локальной БД"

    def test_query_bookings_by_filter(self, db_session):
        """
        Проверить фильтрацию бронирований в локальной БД через ORM-запросы.

        Сценарий:
            1. Создаём несколько бронирований в локальной БД
            2. Делаем SELECT с фильтром
            3. Проверяем результаты
        """
        # 1. Создаём тестовые данные
        test_data = [
            {"id": 9001, "firstname": "Alice", "lastname": "Smith", "totalprice": 100, "depositpaid": True,
             "checkin": "2026-12-01", "checkout": "2026-12-10"},
            {"id": 9002, "firstname": "Bob", "lastname": "Jones", "totalprice": 200, "depositpaid": False,
             "checkin": "2026-12-05", "checkout": "2026-12-15"},
            {"id": 9003, "firstname": "Alice", "lastname": "Brown", "totalprice": 300, "depositpaid": True,
             "checkin": "2026-12-01", "checkout": "2026-12-20"},
        ]

        for data in test_data:
            booking = BookingCache(**data)
            db_session.add(booking)
        db_session.commit()

        # 2. Фильтруем по firstname = "Alice"
        alice_bookings = db_session.query(BookingCache).filter_by(firstname="Alice").all()

        # 3. Проверяем
        assert len(alice_bookings) == 2, f"Ожидали 2 бронирования для Alice, получили {len(alice_bookings)}"
        assert all(b.firstname == "Alice" for b in alice_bookings)

        # Фильтруем по totalprice > 150
        expensive_bookings = db_session.query(BookingCache).filter(BookingCache.totalprice > 150).all()
        assert len(expensive_bookings) == 2
        assert all(b.totalprice > 150 for b in expensive_bookings)

        # Teardown: удаляем тестовые данные
        for data in test_data:
            db_session.query(BookingCache).filter_by(id=data["id"]).delete()
        db_session.commit()
