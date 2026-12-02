# Этот файл/класс нужен для URL, таймаутов, браузера


from pathlib import Path
from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


# Загружаем .env из корня проекта
ROOT_DIR = Path(__file__).parent.parent
load_dotenv(ROOT_DIR / ".env")  # Функция, позволяющая читать файлы .env (по умолчанию Python не видит их) и добавлять все пары КЛЮЧ=ЗНАЧЕНИЕ в системные переменные окружения процесса


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        populate_by_name=True,
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    # UI
    base_url: str = Field(default="https://pfbereg.ru", alias="BASE_URL")
    browser: str = Field(default="chrome", alias="BROWSER")
    headless: bool = Field(default=False, alias="HEADLESS")    # вернуть Тру, если не хочу, чтоб браузер при прогоне открывался
    timeout: int = Field(default=20, alias="DEFAULT_TIMEOUT")

    # API
    api_base_url: str = Field(default="https://restful-booker.herokuapp.com", alias="API_BASE_URL")

    # пути
    logs_dir: Path = ROOT_DIR / "logs"
    screenshots_dir: Path = ROOT_DIR / "screenshots"

    # креды:
    test_user_email: str = Field(default="", alias="TEST_USER_EMAIL")
    test_user_password: str = Field(default="", alias="TEST_USER_PASSWORD")


settings = Settings()
