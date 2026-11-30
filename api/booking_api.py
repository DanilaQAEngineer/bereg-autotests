import allure
import requests


from api.base_api import BaseAPI


class BookingAPI(BaseAPI):
    """ API-методы для работы с бронированиями /booking """

    @allure.step("Метод создания нового бронирования")
    def create_booking(self, booking_data: dict) -> dict:
        """ POST /booking: создание нового бронирование """
        response = self.post("/booking", json=booking_data)
        assert response.status_code == 200, f"Ожидали 200, получили: {response.status_code}: {response.text}"  # Это ассерт на техническую корректность ответа («Запрос ушёл?», «Сервер ответил 200?», «Ответ вообще JSON?»)
        data = response.json()
        assert "bookingid" in data, "В ответе нет 'bookingid'"  # Это ассерт на техническую корректность ответа («Запрос ушёл?», «Сервер ответил 200?», «Ответ вообще JSON?»)
        assert "booking" in data, "В ответе нет 'booking'"  # Это ассерт на техническую корректность ответа («Запрос ушёл?», «Сервер ответил 200?», «Ответ вообще JSON?»)
        return data

    @allure.step("Метод получения бронирования по ID: {booking_id}")
    def get_booking(self, booking_id: int) -> dict:
        """GET /booking/{id}: получение бронирование по ID """
        response = self.get(f"/booking/{booking_id}")
        assert response.status_code == 200, f"Ожидали 200 для ID={booking_id}, получили: {response.status_code}: {response.text}"  # Это ассерт на техническую корректность ответа («Запрос ушёл?», «Сервер ответил 200?», «Ответ вообще JSON?»)
        return response.json()

    @allure.step("Метод получения списка ID бронирований по фильтрам")
    def get_booking_ids(self, params: dict = None) -> list:
        """ GET /booking: получение списка ID бронирований """
        response = self.get("/booking", params=params)
        assert response.status_code == 200, f"Ожидали 200, получили: {response.status_code}: {response.text}"  # Это ассерт на техническую корректность ответа («Запрос ушёл?», «Сервер ответил 200?», «Ответ вообще JSON?»)
        return response.json()

    @allure.step("Метод частичного обновления бронирования {booking_id}")
    def partial_update_booking(self, booking_id: int, token: str, data: dict) -> dict:
        """PATCH /booking/{id}: частичное обновление бронирования """
        headers = {"Cookie": f"token={token}"}
        response = self.patch(f"/booking/{booking_id}", json=data, headers=headers)
        assert response.status_code == 200, f"Ожидали 200, получили: {response.status_code}: {response.text}"  # Это ассерт на техническую корректность ответа («Запрос ушёл?», «Сервер ответил 200?», «Ответ вообще JSON?»)
        return response.json()

    @allure.step("Метод полного обновления бронирования {booking_id}")
    def full_update_booking(self, booking_id: int, token: str, data: dict) -> dict:
        """ PUT /booking/{id}: полное обновление бронирования """
        headers = {"Cookie": f"token={token}"}
        response = self.put(f"/booking/{booking_id}", json=data, headers=headers)
        assert response.status_code == 200, f"Ожидали 200, получили: {response.status_code}: {response.text}"  # Это ассерт на техническую корректность ответа («Запрос ушёл?», «Сервер ответил 200?», «Ответ вообще JSON?»)
        return response.json()

    @allure.step("Метод удаления бронирования {booking_id}")
    def delete_booking(self, booking_id: int, token: str) -> requests.Response:
        """DELETE /booking/{id}: удаляет бронирование """
        headers = {"Cookie": f"token={token}"}
        response = self.delete(f"/booking/{booking_id}", headers=headers)
        # т.к. для DELETE успешный код может быть 201 или 204
        assert response.status_code == 201, f"Ожидали 201, получили: {response.status_code}: {response.text}"  # Это ассерт на техническую корректность ответа («Запрос ушёл?», «Сервер ответил 200?», «Ответ вообще JSON?»)
        return response
