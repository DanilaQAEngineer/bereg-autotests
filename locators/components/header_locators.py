from selenium.webdriver.common.by import By


class LocatorsForHeader:
    """Локаторы элементов хедера"""

    # ==================================================================================================================
    # ОСНОВНОЙ ХЕДЕР
    # ==================================================================================================================
    # Логотип
    LOGO = (By.XPATH, '(//div[contains(@class, "headers-container")]//a[@class="menu-light-icon-fill banner-light-icon-fill"])[1]')

    # Город (слева сверху + его модалка)
    CITY_BUTTON = (By.CSS_SELECTOR, 'div.header__top-inner div[data-param-form_id="city_chooser"]')
    CITY_MODAL = (By.CSS_SELECTOR, 'div.city_chooser_frame div.popup--regions')  # Модалка выбора города
    TITLE_CITY_MODAL = (By.CSS_SELECTOR, 'div.city_chooser_frame div.title')  # Заголовок модалки выбора города
    CLOSE_MODAL_VERIFID_CITY = (By.CSS_SELECTOR, 'div.city_chooser_frame span.jqmClose[title="Закрыть"]')

    # Контакты в шапке сайта:
    PHONE_ICON = (By.CSS_SELECTOR, 'div.header__top-inner a.phones__phone-link')  # Иконка/блок наведения на телефон
    BTN_CALL_ME = (By.XPATH, '(//div[contains(@class, "phones__dropdown")]//div[@data-name="callback"])[1]')  # Кнопка "Заказать звонок" в выпадашке

    # Виджеты (иконки в шапке)
    LK_WIDGET_ICON = (By.CSS_SELECTOR, 'div.header__main-item div[data-ajax-load-block="HEADER_TOGGLE_CABINET"] a.header-cabinet__link')  # Кнопка_иконка "Войти"
    DROPDOWN_LK = (By.CSS_SELECTOR, 'div.header__main-item div.dropdown-menu-inner')  # Вып.меню с разделами ЛК
    FAVORITE_TAB_IN_DROPDOWN = (By.CSS_SELECTOR, 'div.cabinet-dropdown a.dropdown-menu-item[href="/personal/private/"]')
    COMPARE_WIDGET_ICON = (By.CSS_SELECTOR, 'div.line-block div[data-ajax-load-block="HEADER_TOGGLE_COMPARE"] a[title="Список сравниваемых элементов"]')  # Кнопка_иконка "Список сравниваемых элементов"
    COMPARE_COUNTER = (By.XPATH, '(//div[contains(@class, "line-block__item")]//span[@class="icon-count icon-count--compare bg-more-theme count"])[1]')  # Иконка с количеством товаров в сравнении
    FAVORITES_WIDGET_ICON = (By.CSS_SELECTOR, 'div.line-block div[data-ajax-load-block="HEADER_TOGGLE_FAVORITE"] a[title="Избранные товары"]')  # Кнопка_иконка "Избранные товары"
    FAVORITE_COUNTER = (By.XPATH, '(//div[contains(@class, "line-block__item ")]//span[@class="icon-count icon-count--favorite bg-more-theme count"])[1]')  # Иконка с количеством товаров в избранном
    BASKET_WIDGET_ICON = (By.CSS_SELECTOR, 'div.line-block div[data-ajax-load-block="HEADER_TOGGLE_BASKET"] span.header-cart__inner')  # Кнопка_иконка "Корзина"
    BASKET_COUNTER = (By.XPATH, '(//div[contains(@class, "line-block__item ")]//span[@class="header-cart__count bg-more-theme count"])[1]')  # Иконка с количеством товаров в корзине

    # Глобальный поиск
    SEARCH_INPUT = (By.CSS_SELECTOR, 'div[data-ajax-load-block="HEADER_TOGGLE_SEARCH"] input#title-search-input')  # Поле ввода поиска
    SEARCH_BUTTON = (By.CSS_SELECTOR, 'div.search-wrapper button.btn-search[value="Найти"]')  # Кнопка поиска (лупа)
    SEARCH_CLEAR_BTN = (By.CSS_SELECTOR, 'button.btn-clear-search')  # Кнопка удаления запроса из поля (х)
    SEARCH_DROPDOWN = (By.CSS_SELECTOR, 'div.title-search-result div.searche-result.scrollbar')  # Выпадающий список с результатами поиска
    SEARCH_RESULT_ITEMS = (By.CSS_SELECTOR, 'div.title-search-result a.bx_item_block')  # Карточка товара в результирующем списке (в выпадашке)
