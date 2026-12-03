import pytest
import allure

from config.settings import settings

from locators.user_account.account_locators import LocatorsForAccount

from pages.user_account.account_page import AccountPage


@pytest.fixture
def user_account(browser, authorized_user):
    """
        Фикстура с предварительными шагами до тестирования личного кабинета
    """
    browser.get(f'{settings.base_url}/personal/')  # Перехожу в ЛК

    account = AccountPage(authorized_user)  # Прокидываю фикстуру, в которой уже прописали корректную авторизацию
    account.wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки ЛК: когда появится заголовок

    return account
