import allure
import requests


from api.base_api import BaseAPI


class AuthAPI(BaseAPI):
    """ API-методы для авторизации /auth """

    @allure.step("Метод создания токена авторизации")
    def create_token(self, username: str, password: str) -> str:
        """ POST /auth: создает токен """
        response = self.post("/auth", json={"username": username, "password": password})
        assert response.status_code == 200, f"Ожидали 200, получили: {response.status_code}: {response.text}"  # Это ассерт на техническую корректность ответа («Запрос ушёл?», «Сервер ответил 200?», «Ответ вообще JSON?»)
        token = response.json().get("token")
        assert token, "В ответе нет поля 'token'"  # Это ассерт на техническую корректность ответа («Запрос ушёл?», «Сервер ответил 200?», «Ответ вообще JSON?»)
        return token
