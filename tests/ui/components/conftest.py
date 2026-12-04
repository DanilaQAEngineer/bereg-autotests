import pytest

from config.settings import settings

from pages.components.footer import FooterPage
from pages.components.header import HeaderComponents

from locators.components.footer_locators import LocatorsForFooterMenu
from locators.components.header_locators import LocatorsForHeader


    # ==================================================================================================================
    # ХЕДЕР
    # ==================================================================================================================


    # ==================================================================================================================
    # ФУТЕР
    # ==================================================================================================================

@pytest.fixture
def scroll_subscribe_in_footer(browser):
    """
        Фикстура для скролла до подписки в футере
    """
    footer = FooterPage(browser)

    browser.get(settings.base_url)  # Перехожу на главную
    browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")  # Скроллю до футера:

    footer.wait_visible_element(LocatorsForFooterMenu.TITLE_SUBSCRIBES_IN_FOOTER)  # Жду, когда появится название блока: "Подписаться на новости и акции"

    return footer

@pytest.fixture
def open_subscribe_modal_in_footer(scroll_subscribe_in_footer):
    """
        Фикстура для клика по кнопке "Подписаться" в футере (открытие модалки "Подписка на рассылку")
    """
    footer = scroll_subscribe_in_footer

    (
        footer.click_element(LocatorsForFooterMenu.BTN_SUBSCRIBES_IN_FOOTER)
        .wait_visible_element(LocatorsForFooterMenu.MODAL_SUBSCRIBES)  # Жду появления на странице модалки "Подписка на рассылку"
     )

    return footer
    # ==================================================================================================================