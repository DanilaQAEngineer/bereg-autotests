from selenium.webdriver.common.by import By


class LocatorsForListing:
    """Локаторы для страниц листинга (Каталог, Поиск)"""

    # ==================================================================================================================
    # СТРАНИЦА КАТАЛОГА :
    TITLE_IN_CATALOG = (By.CSS_SELECTOR, 'div.topic h1#pagetitle')
    BTN_ADDED_CARD_IN_COMPARE = (By.CSS_SELECTOR, 'div.item-action button[data-action="compare"]')  # В сравнение
    BTN_ADDED_CARD_IN_FAVORITE = (By.CSS_SELECTOR, 'div.item-action button[data-action="favorite"]')  # В избранное
    BTN_ADDED_CARD_IN_BASKET = (By.CSS_SELECTOR, 'div.buy_block span[data-action="basket"]')  # В корзину

    NOTICE_AFTER_ADDED_CARD = (By.CSS_SELECTOR, 'div.notice-surface div.notice__inner')  # Само уведомление об успешности добавления
    TITLE_NOTICE_AFTER_ADDED_CARD = (By.CSS_SELECTOR, 'div.notice-surface div.notice__inner div.notice__title')  # Заголовок уведомления об успешности добавления
    # ==================================================================================================================

    # ==================================================================================================================
    # СТРАНИЦА КАТАЛОГА > СОРТИРОВКА :
    # ==================================================================================================================
    SORT_DROPDOWN = (By.CSS_SELECTOR, 'div.section-content-wrapper div.filter-panel__sort')    # Кнопка выбора сортировки на странице
    ASC_SORT_PRICE = (By.XPATH, '//div[contains(@class, "dropdown-select__list-item")]//span[text()="Сначала дешевые"]')  # Выбор в выпадающем списке сортировки "Сначала дешевые"
    DESC_SORT_PRICE = (By.XPATH, '//div[contains(@class, "dropdown-select__list-item")]//span[text()="Сначала дорогие"]')    # Выбор в выпадающем списке сортировки "Сначала дорогие"

    # ==================================================================================================================
    # СТРАНИЦА С РЕЗУЛЬТАТАМИ ПОИСКА ПО САЙТУ :
    # ==================================================================================================================

    # ==================================================================================================================
    # СТРАНИЦА С РЕЗУЛЬТАТАМИ ПОИСКА ПО САЙТУ > КАРТОЧКИ ТОВАРОВ НА СТРАНИЦЕ :
    # ==================================================================================================================
    BREADCRUMBS_ON_PAGE_RESULTS = (By.CSS_SELECTOR, 'div.main div.breadcrumbs')  # Хлебные крошки
    TITLE_ON_PAGE_RESULTS = (By.CSS_SELECTOR, 'div.topic h1#pagetitle')
    COUNT_CARDS_AFTER_SEARCH = (By.CSS_SELECTOR, 'div.topic span.element-count')  # Количество товаров по поиску
    SEARCH_INPUT_ON_PAGE_WITH_RESULTS = (By.CSS_SELECTOR, 'div.container input.search-input')  # Строка поиска
    FILTERS_AND_SORT_ON_PAGE_WITH_RESULTS = (By.CSS_SELECTOR, 'div.main-wrapper div.filter-panel')  # Блок фильтров
    PRODUCT_CARDS = (By.CSS_SELECTOR, 'div.catalog-block div.catalog-item')  # Общий класс карточки товара на странице каталога
    PRICE_IN_CARD_SEARCH_PAGE_WITH_RESULTS = (By.CSS_SELECTOR, 'div.catalog-block__info-top span.price__new-val')  # Цена в карточке
    TITLE_IN_CARD_SEARCH_PAGE_WITH_RESULTS = (By.CSS_SELECTOR, 'div.catalog-block__info-top a.switcher-title')  # Название в карточке
    BTN_LOAD_MORE_CARDS = (By.CSS_SELECTOR, 'div.bottom_nav_wrapper span.btn-transparent')  # Кнопка "Загрузить ещё"
    PAGINATION = (By.CSS_SELECTOR, 'div.bottom_nav_wrapper a.arrows-pagination__next')  # Пагинация
    PAGE_2_IN_PAGINATION = (By.XPATH, '//div[contains(@class, "bottom_nav_wrapper")]//span[text()="2"]')  # Активная стр 2 в пагинации (после клика "Загрузить ещё")
    PAGE_3_IN_PAGINATION = (By.XPATH,'//div[contains(@class, "bottom_nav_wrapper")]//span[text()="3"]')  # Активная стр 2 в пагинации (после клика "Загрузить ещё")
    BTN_NEXT_PAGE_IN_PAGINATION = (By.CSS_SELECTOR, 'div.bottom_nav_wrapper a[title="След."]')  # Кнопка > в пагинации (сл.страница)
    BTN_PREV_PAGE_IN_PAGINATION = (By.CSS_SELECTOR, 'div.bottom_nav_wrapper a[title="Пред."]')  # Кнопка < в пагинации (сл.страница)
    # PRODUCT_NAME = (By.CSS_SELECTOR, 'div.catalog-block div.catalog-item a.dark_link')  # Локатор названия карточки (для дальнейшего перехода карточку товара)
    # BTN_FAST_WATCH = (By.CSS_SELECTOR, 'div.catalog-block div.btn-default[data-name="fast_view"]')  # Кнопка "Быстрый просмотр"
    # PRICE_NEW = (By.CSS_SELECTOR, 'div.catalog-block span.price__new-val')  # Актуальная цена в карточке товара
    # PRICE_OLD = (By.CSS_SELECTOR, 'div.catalog-block span.price__old-val')  # Старая цена в карточке товара (зачёркнутая)

    # ==================================================================================================================
    # СТРАНИЦА С РЕЗУЛЬТАТАМИ ПОИСКА ПО САЙТУ > СОРТИРОВКА :
    # ==================================================================================================================
    SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE = (By.XPATH, '(//div[contains(@class, "filter-compact-block")]//span[text()="По релевантности"])[1]')  # Кнопка выбора сортировки на странице
    DROPDOWN_SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE = (By.XPATH, '(//div[@class="dropdown-select__list dropdown-menu-wrapper"])[2]')  # Дропдаун с параметрами сортировки
    SELECT_ASC_SORT_BY_PRICE_IN_DROPDOWN = (By.XPATH, '(//a[text()="Сначала дешевые"])[2]')  # Параметр сортировки "Сначала дешёвые" в вып.списке
    SELECT_DESC_SORT_BY_PRICE_IN_DROPDOWN = (By.XPATH, '(//a[text()="Сначала дорогие"])[2]')  # Параметр сортировки "Сначала дешёвые" в вып.списке
    SELECT_ASC_SORT_BY_ALPHABET_IN_DROPDOWN = (By.XPATH, '(//a[text()="С начала алфавита"])[2]')  # Параметр сортировки "С начала алфавита" в вып.списке
    SELECT_DESC_SORT_BY_ALPHABET_IN_DROPDOWN = (By.XPATH, '(//a[text()="С конца алфавита"])[2]')  # Параметр сортировки "С конца алфавита" в вып.списке