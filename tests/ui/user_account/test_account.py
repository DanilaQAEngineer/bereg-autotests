import pytest
import allure

from locators.user_account.account_locators import LocatorsForAccount


@allure.feature('Личный кабинет')
@allure.story('Проверить переключение табов ЛК')
@pytest.mark.smoke
def test_account_tabs_navigation(browser, user_account):
    """ Проверить, что: переход по табам личного кабинета работает корректно """

    account = user_account  # Фикстура с предварительными шагами: Перейти на главную > Кликнуть виджет "Войти" > Залогиниться с действительными данными (внутри фикстура) > Подождать уведомления об успешности авторизации > Открыть ЛК

    #    Проверяю, что при переходе в ЛК попадаем на таб "Личный кабинет"
    assert "/personal/" in browser.current_url, 'URL не изменился: переход в "ЛК: Мой кабинет" не произошел'
    assert "личный кабинет" in account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "личный кабинет", получили: "{account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}"'

    #    1. Переключение на таб "Личные данные":
    (
        account.click_element(LocatorsForAccount.TAB_PERSONAL_DATA)  # Кликаю по табу "Личные данные"
        .wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки страницы: когда появится заголовок таба
    )
    assert "/personal/private/" in browser.current_url, 'URL не изменился: переход в "ЛК: Личные данные" не произошел'
    assert "персональные данные" in account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "персональные данные", получили: "{account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}"'

    #    2. Переключение на таб "Личный счёт":
    (
        account.click_element(LocatorsForAccount.TAB_PERSONAL_CHECK)  # Кликаю по табу "Личные данные"
        .wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки страницы: когда появится заголовок таба
    )
    assert "/personal/account/" in browser.current_url, 'URL не изменился: переход в "ЛК: Личный счёт" не произошел'
    assert "внутренний счет" in account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "внутренний счет", получили: "{account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}"'
    #    Постусловие:
    (
        account.click_element(LocatorsForAccount.BREADCRUMBS_PERSONAL_CABINET)  # Кликнуть в ХК на "Личный кабинет", т.к. бокового меню с табами на странице этого раздела нет
        .wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки страницы: когда появится заголовок таба
    )

    #    3. Переключение на таб "Заказы":
    (
        account.click_element(LocatorsForAccount.TAB_ORDERS)  # Кликаю по табу "Заказы"
        .wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки страницы: когда появится заголовок таба
    )
    assert "/personal/orders/" in browser.current_url, 'URL не изменился: переход в "ЛК: Заказы" не произошел'
    assert "заказы" in account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "заказы", получили: "{account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}"'

    #    4. Переключение на таб "Профили заказов":
    (
        account.click_element(LocatorsForAccount.TAB_PROFILE_ORDERS)  # Кликаю по табу "Профили заказов"
        .wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки страницы: когда появится заголовок таба
    )
    assert "/personal/profiles/" in browser.current_url, 'URL не изменился: переход в "ЛК: Профили заказов" не произошел'
    assert "профили заказов" in account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "профили заказов", получили: "{account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}"'

    #    5. Переключение на таб "Подписки":
    (
        account.click_element(LocatorsForAccount.TAB_SUBSCRIBES)  # Кликаю по табу "Подписки"
        .wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки страницы: когда появится заголовок таба
    )
    assert "/personal/subscribe/" in browser.current_url, 'URL не изменился: переход в "ЛК: Подписки" не произошел'
    assert "подписки" in account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "подписки", получили: "{account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}"'

    #    6. Переключение на таб "Избранные товары":
    (
        account.click_element(LocatorsForAccount.TAB_FAVORITE_CARDS)  # Кликаю по табу "Избранные товары"
        .wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки страницы: когда появится заголовок таба
    )
    assert "/personal/favorite/" in browser.current_url, 'URL не изменился: переход в "ЛК: Избранные товары" не произошел'
    assert "избранные товары" in account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "подписки", получили: "{account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}"'

    #    7. Переключение на таб "Помощь":
    (
        account.click_element(LocatorsForAccount.TAB_HELP)  # Кликаю по табу "Помощь"
        .wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки страницы: когда появится заголовок таба
    )
    assert "/help/faq/" in browser.current_url, 'URL не изменился: переход на страницу "Главная–Помощь: Вопросы и ответы" не произошел'
    assert "вопросы и ответы" in account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "вопросы и ответы", получили: "{account.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}"'


@allure.feature('')
@allure.story('')
@pytest.mark.smoke
def test_account_logout(browser, user_account):
    """
    Проверить, что: по клику "Выйти" происходит разлогин
    """
    account = user_account  # Фикстура с предварительными шагами: Перейти на главную > Кликнуть виджет "Войти" > Залогиниться с действительными данными (внутри фикстура) > Подождать уведомления об успешности авторизации > Открыть ЛК

    url_before_click_btn_exit = browser.current_url#; print(f'URL до клика таба "Избранные товары": {url_before_click_btn_exit}')
    account.click_btn_exit()
    url_after_click_btn_exit = browser.current_url#; print(f'URL после клика таба "Избранные товары": {url_after_click_btn_exit}')
    assert url_before_click_btn_exit != url_after_click_btn_exit, 'URL не изменился после выхода из учётной записи'
