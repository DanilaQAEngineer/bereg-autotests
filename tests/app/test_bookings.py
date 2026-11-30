import pytest
import allure


@allure.feature("Bereg App API")
@allure.story("CRUD бронирований")
class TestBookingsCRUD:

    def test_create_booking_and_verify_in_db(self, client, db_session):
        """Проверить создание бронирования через API и проверку в БД."""
        from app.models import Booking

        payload = {
            "firstname": "Danila",
            "lastname": "QA",
            "totalprice": 500,
            "depositpaid": True,
            "checkin": "2026-12-01",
            "checkout": "2026-12-10",
            "additionalneeds": "WiFi"
        }

        # 1. Создаём через API
        response = client.post("/bookings/", json=payload)
        assert response.status_code == 200
        booking_id = response.json()["id"]

        # 2. Проверяем через API
        get_response = client.get(f"/bookings/{booking_id}")
        assert get_response.status_code == 200
        assert get_response.json()["firstname"] == "Danila"

        # 3. Проверяем напрямую в БД (это и есть "проверка записи в БД"!)
        db_booking = db_session.query(Booking).filter(Booking.id == booking_id).first()
        assert db_booking is not None, "Бронирование не найдено в БД"
        assert db_booking.firstname == "Danila"
        assert db_booking.totalprice == 500
        assert db_booking.created_at is not None, "created_at не был установлен"

    def test_update_booking_changes_in_db(self, client, db_session):
        """Проверить, что обновление через API меняет данные в БД."""
        from app.models import Booking

        # Создаём
        payload = {"firstname": "Original", "lastname": "Name", "totalprice": 100,
                   "checkin": "2026-12-01", "checkout": "2026-12-10"}
        created = client.post("/bookings/", json=payload).json()
        booking_id = created["id"]

        # Обновляем
        update_payload = {"firstname": "Updated", "lastname": "Name", "totalprice": 999,
                          "checkin": "2026-12-01", "checkout": "2026-12-10"}
        response = client.put(f"/bookings/{booking_id}", json=update_payload)
        assert response.status_code == 200

        # Проверяем в БД
        db_booking = db_session.query(Booking).filter(Booking.id == booking_id).first()
        assert db_booking.firstname == "Updated"
        assert db_booking.totalprice == 999

    def test_delete_booking_removes_from_db(self, client, db_session):
        """Проверить, что удаление через API убирает запись из БД."""
        from app.models import Booking

        # Создаём
        payload = {"firstname": "ToDelete", "lastname": "User", "totalprice": 1,
                   "checkin": "2026-12-01", "checkout": "2026-12-10"}
        created = client.post("/bookings/", json=payload).json()
        booking_id = created["id"]

        # Удаляем
        response = client.delete(f"/bookings/{booking_id}")
        assert response.status_code == 200

        # Проверяем в БД
        db_booking = db_session.query(Booking).filter(Booking.id == booking_id).first()
        assert db_booking is None, "Бронирование должно было быть удалено из БД"
