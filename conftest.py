# Нужен для фикстуры driver + скриншот при падении + браузер через параметр


import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.components.auth_locators import LocatorsForAuthModal
from pages.components.header import HeaderComponents
from locators.components.auth_locators import LocatorsForAuthModal
from locators.components.header_locators import LocatorsForHeader
from pages.components.auth_modal import AuthModalComponent
from config.settings import settings
from utils.logger import get_logger


log = get_logger()


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=settings.browser,
        help="Браузер: chrome / firefox",
    )
    parser.addoption(
        "--headless",
        action="store",
        default=str(settings.headless),
        help="Запуск без UI: true / false",
    )


@pytest.fixture(scope="function")
def browser(request):
    """Запускает браузер ТОЛЬКО для UI-тестов."""

    # Проверяем маркер ДО запуска драйвера
    if request.node.get_closest_marker("api"):
        yield None  # ВАЖНО: используем yield, а не return
        return

    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless").lower() == "true"

    log.info(f"Запуск браузера: {browser}, headless={headless}")

    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--incognito")
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-gpu")
        d = webdriver.Chrome(options=options)
    elif browser == "firefox":
        from selenium.webdriver.firefox.options import Options as FirefoxOptions
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        d = webdriver.Firefox(options=options)
    else:
        raise ValueError(f"Неподдерживаемый браузер: {browser}")

    d.implicitly_wait(0)  # используем только явные ожидания
    yield d

    log.info("Закрытие браузера")
    d.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """Скриншот при падении теста."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("browser")
        if driver:
            settings.screenshots_dir.mkdir(exist_ok=True)
            name = f"{item.name}.png"
            path = settings.screenshots_dir / name
            try:
                driver.save_screenshot(str(path))
                log.error(f"Скриншот падения: {path}")
            except Exception as e:
                log.error(f"Не удалось сохранить скриншот: {e}")


@pytest.fixture(autouse=True)
def clean_browser_state(browser, request):
    """ Автоматически очищает состояние браузера после каждого UI-теста """

    yield  # Выполняем тест

    # Проверяем, есть ли вообще браузер (для API-тестов его нет) + Пропускаем очистку для API-тестов
    if request.node.get_closest_marker("api") or browser is None:
        return

    # После теста:
    try:
        browser.delete_all_cookies()
        browser.execute_script("window.localStorage.clear();")
        browser.execute_script("window.sessionStorage.clear();")
    except Exception as e:
        # Добавил обработку ошибок, чтобы если браузер уже закрылся,
        # фикстура не роняла отчет об ошибке очистки
        log.warning(f"Не удалось очистить состояние браузера: {e}")

    # Переход на главную закомментирован, так как он выполняется в начале каждого теста явно
    # browser.get("https://pfbereg.ru/")


@pytest.fixture
def authorized_user(browser):
    """ Фикстура, возвращающая драйвер, в котором пользователь уже авторизован """
    browser.get(settings.base_url)
    header = HeaderComponents(browser)
    auth = AuthModalComponent(browser)
    email = settings.test_user_email
    password = settings.test_user_password

    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)  # Кликаю виджет "Войти" в хедере
    (
        auth.enter_text(LocatorsForAuthModal.INPUT_LOGIN, email)
        .enter_text(LocatorsForAuthModal.INPUT_PASSWORD, password)
        .click_element(LocatorsForAuthModal.BTN_LOGIN)  # Кликаю кнопку "Войти"
        .wait_visible_element(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH)  # Жду появления уведомления об успешности авторизации
    )

    yield browser  # Отдаем драйвер в тест
    # (Здесь можно добавить разлогин, если нужно, но при закрытии браузера сессия и так сбросится)
