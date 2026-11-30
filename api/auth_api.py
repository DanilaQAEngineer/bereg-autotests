# Класс с методами для /auth


import allure
import requests


from api.base_api import BaseAPI


class AuthAPI(BaseAPI):
    """ API-методы для авторизации """

    @allure.step("Метод создания токена авторизации")
    def create_token(self, username: str, password: str) -> str:
        """ POST /auth: создает токен """

        response = self.post("/auth", json={"username": username, "password": password})
        assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}: {response.text}"
        return response.json().get("token")
