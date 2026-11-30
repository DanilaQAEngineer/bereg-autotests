# Базовый класс для API (аналог BasePage)


import allure
import requests
from requests.exceptions import RequestException
from config.settings import settings


class BaseAPI:
    """ Базовый класс для API-запросов (аналог BasePage для UI) """

    def __init__(self):
        self.base_url = settings.api_base_url
        self.session = requests.Session()
        self.session.headers.update(
            {
            "Content-Type": "application/json",
            "Accept": "application/json"
            }
        )

    @allure.step("GET-запрос к {endpoint}")
    def get(self, endpoint: str, params: dict = None) -> requests.Response:
        """ Выполняет GET запрос """
        url = f"{self.base_url}{endpoint}"
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response
        except RequestException as e:
            raise AssertionError(f"GET запрос к {url} failed: {e}")

    @allure.step("POST-запрос к {endpoint}")
    def post(self, endpoint: str, json: dict = None) -> requests.Response:
        """ Выполняет POST запрос """
        url = f"{self.base_url}{endpoint}"
        try:
            response = self.session.post(url, json=json, timeout=10)
            return response  # Не вызываем raise_for_status, т.к. иногда ожидаем 400/401
        except RequestException as e:
            raise AssertionError(f"POST запрос к {url} failed: {e}")

    @allure.step("PUT-запрос к {endpoint}")
    def put(self, endpoint: str, json: dict = None) -> requests.Response:
        """ Выполняет PUT запрос """
        url = f"{self.base_url}{endpoint}"
        try:
            response = self.session.put(url, json=json, timeout=10)
            response.raise_for_status()
            return response
        except RequestException as e:
            raise AssertionError(f"PUT запрос к {url} failed: {e}")

    @allure.step("DELETE-запрос к {endpoint}")
    def delete(self, endpoint: str, headers: dict = None) -> requests.Response:
        """ Выполняет DELETE запрос """
        url = f"{self.base_url}{endpoint}"
        try:
            response = self.session.delete(url, headers=headers, timeout=10)
            return response
        except RequestException as e:
            raise AssertionError(f"DELETE запрос к {url} failed: {e}")
