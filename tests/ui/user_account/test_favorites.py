import pytest
import allure

from config.settings import settings

from locators.user_account.account_locators import LocatorsForAccount


@allure.feature('Личный кабинет')
@allure.story('Таб "Избранные товары": Базовые проверки страницы раздела')
@pytest.mark.smoke
def test_check_favorite_tab_in_user_account(browser, added_card_in_favorite):
    """ Базовые проверки таба "Избранные товары" """
    favorite_tab = added_card_in_favorite  # Прокидываю фикстуру (2 в 1), в которой уже прописали авторизацию с действительными данными + добавление товара в избранное

    browser.get(f'{settings.base_url}/personal/favorite/')  # Переходим на страницу раздела "Избранные товары" (Личный кабинет)

    assert "/personal/favorite/" in browser.current_url, 'Переход на страницу раздела "Избранные товары" не произошел'
    assert favorite_tab.is_visible_element(LocatorsForAccount.BREADCRUMBS_IN_USER_ACCOUNT), 'Хлебных крошек в разделе "Избранные товары" нет'
    assert "избранные товары" in favorite_tab.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "избранные товары", получили: {favorite_tab.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}'
    assert favorite_tab.is_visible_element(LocatorsForAccount.BTN_CLEAR_IN_FAVORITE_TAB), 'Кнопки "Очистить" в разделе "Избранные товары" нет'
    assert favorite_tab.is_visible_element(LocatorsForAccount.CARDS_IN_FAVORITE_TAB), 'Карточек товаров в разделе "Избранные товары" нет'


@allure.feature('Личный кабинет')
@allure.story('Таб "Избранные товары": Удаление карточек товаров из раздела')
@pytest.mark.smoke
def test_click_btn_clear_in_favorite_tab(browser, added_card_in_favorite):
    """ Проверить, что по клику кнопки "Очистить" карточки из раздела удаляются """
    favorite_tab = added_card_in_favorite  # Прокидываю фикстуру (2 в 1), в которой уже прописали авторизацию с действительными данными + добавление товара в избранное

    browser.get(f'{settings.base_url}/personal/favorite/')  # Переходим на страницу раздела "Избранные товары" (Личный кабинет)
    favorite_tab.click_element(LocatorsForAccount.BTN_CLEAR_IN_FAVORITE_TAB)

    assert favorite_tab.is_invisible_element(LocatorsForAccount.CARDS_IN_FAVORITE_TAB), 'На странице раздела "Избранные товары" есть карточки товаров'
    assert "список избранных элементов пуст" in favorite_tab.check_text(LocatorsForAccount.TEXT_EMPTY_PAGE_IN_FAVORITE_TAB).lower(), \
        f'Ожидали текстовку про "список избранных элементов пуст", получили: {favorite_tab.check_text(LocatorsForAccount.TEXT_EMPTY_PAGE_IN_FAVORITE_TAB).lower()}'
