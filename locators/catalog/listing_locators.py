from selenium.webdriver.common.by import By


class LocatorsForListing:
    """Локаторы для страниц листинга (Каталог, Поиск)"""

    URL_PAGE_WITH_SORT = 'https://pfbereg.ru/catalog/aksessuary1/'

    # ==================================================================================================================
    # СТРАНИЦА КАТАЛОГА > СОРТИРОВКА :
    # ==================================================================================================================
    SORT_DROPDOWN = (By.CSS_SELECTOR, 'div.section-content-wrapper div.filter-panel__sort')    # Кнопка выбора сортировки на странице
    ASC_SORT_PRICE = (By.XPATH, '//div[contains(@class, "dropdown-select__list-item")]//span[text()="Сначала дешевые"]')  # Выбор в выпадающем списке сортировки "Сначала дешевые"
    DESC_SORT_PRICE = (By.XPATH, '//div[contains(@class, "dropdown-select__list-item")]//span[text()="Сначала дорогие"]')    # Выбор в выпадающем списке сортировки "Сначала дорогие"

    # ==================================================================================================================
    # СТРАНИЦА С РЕЗУЛЬТАТАМИ ПОИСКА ПО САЙТУ > СОРТИРОВКА :
    # ==================================================================================================================
    SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE = (By.XPATH, '(//div[contains(@class, "line-block__item")]//span[text()="По релевантности"])[3]')  # Кнопка выбора сортировки на странице

    # ==================================================================================================================
    # СТРАНИЦА С РЕЗУЛЬТАТАМИ ПОИСКА ПО САЙТУ > КАРТОЧКИ ТОВАРОВ НА СТРАНИЦЕ :
    # ==================================================================================================================
    PRODUCT_CARDS = (By.CSS_SELECTOR, 'div.catalog-block div.catalog-item')  # Общий класс карточки товара на странице каталога
    PRODUCT_NAME = (By.CSS_SELECTOR, 'div.catalog-block div.catalog-item a.dark_link')  # Локатор названия карточки (для дальнейшего перехода карточку товара)
    BTN_FAST_WATCH = (By.CSS_SELECTOR, 'div.catalog-block div.btn-default[data-name="fast_view"]')  # Кнопка "Быстрый просмотр"
    PRICE_NEW = (By.CSS_SELECTOR, 'div.catalog-block span.price__new-val')  # Актуальная цена в карточке товара
    PRICE_OLD = (By.CSS_SELECTOR, 'div.catalog-block span.price__old-val')  # Старая цена в карточке товара (зачёркнутая)
