from selenium.webdriver.common.by import By


class LocatorsForAccount:
    """ Локаторы для личного кабинета """

    # ==================================================================================================================
    # ЛК > БОКОВОЕ МЕНЮ С РАЗДЕЛАМИ ЛК :
    # ==================================================================================================================
    #    Заголовки:
    BREADCRUMBS_IN_USER_ACCOUNT = (By.CSS_SELECTOR, 'div#navigation div.breadcrumbs')
    ORDERS_BREADCRUMBS_IN_USER_ACCOUNT = (By.CSS_SELECTOR, 'div#navigation div.breadcrumbs a.breadcrumbs__link[title="Заказы"]')  # ХК > "Заказы"
    TITLE_IN_TAB = (By.CSS_SELECTOR, 'div.main div.page-top-info h1[id="pagetitle"]')  # Заголовок в табах кабинет

    #    Хлебные крошки:  (нужен для возврата в ЛК, т.к. в некоторых табах непонятно куда редиректит (не в пределах ЛК))
    BREADCRUMBS_PERSONAL_CABINET = (By.CSS_SELECTOR, 'div.cowl a[title="Личный кабинет"]')

    TAB_PERSONAL_CABINET = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/index.php"]')  # Мой кабинет
    TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/private/"]')  # Личные данные
    TAB_PERSONAL_CHECK = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/account/"]')  # Личный счёт
    TAB_ORDERS = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/orders/"]')  # Заказы
    TAB_PROFILE_ORDERS = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/profiles/"]')  # Профили заказов
    TAB_SUBSCRIBES = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/subscribe/"]')  # Подписки
    TAB_FAVORITE_CARDS = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/favorite/"')  # Избранные товары
    TAB_HELP = (By.CSS_SELECTOR, 'div.left_block a[href="/help/faq/"]')  # Помощь
    BTN_EXIT = (By.XPATH, '(//*[@class="dark_link top-level-link rounded-x  link-with-flag"])[8]')  # Выйти из ЛК

    # ==================================================================================================================
    # ЛК > ТАБ "ИЗБРАННЫЕ ТОВАРЫ" :
    # ==================================================================================================================
    CARDS_IN_FAVORITE_TAB = (By.CSS_SELECTOR, 'div.catalog-block div.catalog-item')
    TEXT_EMPTY_PAGE_IN_FAVORITE_TAB = (By.CSS_SELECTOR, 'div.cabinte-page div.alert-success')  # Избранные товары > Текстовка на странице пустого раздела

    BTN_CLEAR_IN_FAVORITE_TAB = (By.CSS_SELECTOR, 'div.topic div.js_clear_favorits')  # Избранные товары > Кнопка "Очистить"

    # ==================================================================================================================
    # ЛК > ТАБ "ЗАКАЗЫ" :
    # ==================================================================================================================
    TEXT_EMPTY_PAGE_ORDERS = (By.CSS_SELECTOR, 'div.cabinte-page div.alert-warning')  # Заказы > Текстовка на странице пустого раздела (когда по фильтрам нет результатов)
    FILTERS_PANEL = (By.CSS_SELECTOR, 'div.right_block div.filter-panel')  # Заказы > Меню фильтров
    SORT_STATUS_ORDER = (By.CSS_SELECTOR, 'div.content-md div[data-name="by_status"] div.dropdown-select__title')  # Фильтр "Статус заказа"
    DROPDOWN_STATUS_ORDER = (By.XPATH, '(//div[@role="menu"]//div[@class="dropdown-menu-inner rounded-x"])[1]')  # Фильтр "Статус заказа" > Выпадающее меню с параметрами фильтров
    SELECT_STATUS_BY_OTMENA = (By.XPATH, '(//div[@class="dropdown-menu-inner rounded-x"]//span[text()="Отменен"])[1]')  # Дропдаун "Статус заказа" > Параметр "Отменен"
    SELECT_STATUS_BY_VYPOLNEN = (By.XPATH, '(//div[@class="dropdown-menu-inner rounded-x"]//span[text()="Выполнен"])[1]')  # Дропдаун "Статус заказа" > Выполнен
    SORT_STATUS_PAYMENT = (By.CSS_SELECTOR, 'div.content-md div[data-name="by_payed"] div.dropdown-select__title')  # Фильтр "Статус оплаты"
    DROPDOWN_STATUS_PAYMENT = (By.XPATH, '(//div[@role="menu"]//div[@class="dropdown-menu-inner rounded-x"])[2]')  # Фильтр "Статус оплаты" > Выпадающее меню с параметрами фильтров
    SELECT_STATUS_BY_DONT_PAYMENT = (By.XPATH, '(//div[@class="dropdown-menu-inner rounded-x"]//span[text()="Не оплачен"])[1]')  # Дропдаун "Статус оплаты" > Параметр "Не оплачен"
    SORT_PERIOD = (By.CSS_SELECTOR, 'div.content-md div[data-name="by_year"] div.dropdown-select__title')  # Сортировка "Период"(//span[text()="2026"])[1]
    DROPDOWN_PERIOD = (By.XPATH, '(//div[@role="menu"]//div[@class="dropdown-menu-inner rounded-x"])[3]')  # Фильтр "Период" > Выпадающее меню с параметрами фильтров
    SELECT_2026_PERIOD = (By.XPATH, '(//div[@class="dropdown-menu-inner rounded-x"]//span[text()="2026"])[1]')  # Дропдаун "Период" > 2026
    CHECK_MESSAGE_IN_EMPTY_PAGE = (By.CSS_SELECTOR, 'div.personal__block div.alert-warning')  # Заказы > Текстовка на странице пустого раздела
    CHECK_ORDER_STATUS = (By.CSS_SELECTOR, 'div.orders__order__wrapper div.order__status__value')  # Заказы > арточка заказа > Поле "Статус"

    ORDER_CARD = (By.CSS_SELECTOR, 'div.personal__block--orders a.item-link-absolute')  # Карточка заказа (для перехода внутрь заказа)
    TITLE_ORDER_CARD = (By.CSS_SELECTOR, 'div.orders__order__title a.dark_link')  # Карточка заказа > Название
    ORDER_STATUS_IN_CARD = (By.CSS_SELECTOR, 'div.order__status__value')  # Карточка заказа > Статус заказа
    BTN_REPEAT_ORDER = (By.CSS_SELECTOR, 'div.orders__order__body-right a.btn-default')  # Заказы > Кнопка "Повторить заказ" (может падать, возможно, придётся XPATH юзать)

    #    --- Карточка заказа :
    BLOCK_ORDER_STATUS_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order-pane__col div.order__bar')  # Карточка заказа > Блок со статусом заказа
    TITLE_ORDER_STATUS_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order-pane__col div.order__status__value')  # Карточка заказа > Блок со статусом заказа (текст статуса в блоке)

    BLOCK_POKUPATEL_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order-pane__col div.order__info#order__props')  # Карточка заказа > Блок "Покупатель"
    BTN_PODROBNEE_IN_BLOCK_POKUPATEL_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order-pane__col div.order__info#order__props div.order__info__items-toggle')  # Карточка заказа > Блок "Покупатель" > Кнопка "Подробнее"

    BLOCK_OPLATA_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order-pane__col div.order__info#order__payments')  # Карточка заказа > Блок "Способ оплаты"
    BLOCK_DOSTAVKA_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order-pane__col div.order__info#order__shipments')  # Карточка заказа > Блок "Способ доставки"
    BLOCK_ITEM_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order-pane__col div.order__cart__item')  # Карточка заказа > Блок с карточкой товара, который в заказе был
    TITLE_IN_BLOCK_ITEM_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order__cart__item__body div.order__cart__item__name a.dark_link')  # Карточка заказа > Блок с карточкой товара, который в заказе был > Название карточки
    BTN_IN_FAV_IN_BLOCK_ITEM_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order-pane__col button[data-action="favorite"]')  # Карточка заказа > Блок с карточкой товара, который в заказе был > Кнопка "В избранное"
    BLOCK_ITOGO_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order-pane__col div.order__card')  # Карточка заказа > Блок "Итого"
    BTN_REPEAT_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.order-pane__col a.btn-transparent-border')  # Карточка заказа > Блок "Итого" > Кнопка "Повторить заказ" (в самом заказе)

    BTN_ASK_QUESTION_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.topic a.order__ask-question')  # Карточка заказа > Кнопка "Задать вопрос" (в самом заказе)
    BTN_NAZAD_QUESTION_IN_ORDER_CARD = (By.CSS_SELECTOR, 'div.bottom-links-block a.back-url')  # Карточка заказа > Кнопка "Назад к списку"

    NOTICE_AFTER_ADDED_IN_FAV = (By.CSS_SELECTOR, 'div.notice-surface div.notice-surface__inner')  # Уведомление после добавления товара в избранное
    TITLE_NOTICE_AFTER_ADDED_IN_FAV = (By.CSS_SELECTOR, 'div.notice-surface div.notice-surface__inner div.notice__title')  # аголовок уведомления после добавления товара в избранное

    # ==================================================================================================================
    # ЛК > ТАБ "ЛИЧНЫЕ ДАННЫЕ" :
    # ==================================================================================================================
    TITLE_IN_CONTACT_BLOCK = (By.CSS_SELECTOR, 'div.form h4')  # ЛК > Личные данные > Заголовок "Контактные данные"
    INPUT_NAME_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body input#NAME')  # ЛК > Личные данные > Поле "ФИО"
    INPUT_EMAIL_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body input#EMAIL')  # ЛК > Личные данные > Поле "E-mail"
    INPUT_PHONE_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body input#PERSONAL_PHONE')  # ЛК > Личные данные > Поле "Телефон"

    ERROR_INPUT_NAME_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body label#NAME-error')  # ЛК > Личные данные > Ошибка "This field is required." под полем "ФИО"
    ERROR_INPUT_EMAIL_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body label#EMAIL-error')  # ЛК > Личные данные > Ошибка "This field is required." под полем "E-mail"
    ERROR_INPUT_PHONE_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body label#PERSONAL_PHONE-error')  # ЛК > Личные данные > Ошибка "This field is required." под полем "Телефон"

    BTN_SAVE_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-footer button[name="save"]')  # ЛК > Личные данные > Кнопка "Сохранить изменения"

    MSG_AFTER_SAVING_NEW_DATA = (By.CSS_SELECTOR, 'div.cabinte-page div.alert-success')  # ЛК > Личные данные > Сообщение "Изменения сохранены" после редактирования данных
    NOTICE_WITH_ERROR = (By.CSS_SELECTOR, 'div.cabinte-page div.alert-danger')  # ЛК > Личные данные > Уведомление "Неверный email." после редактирования данных (когда почту без точки указываем и сохраняем)

    # ==================================================================================================================
    # ЛК > ТАБ "ПОДПИСКИ" :
    # ==================================================================================================================
    TITLE_IN_TAB_SUBSCRIBES = (By.XPATH, '(//h4[text()="Настройки подписки"])')  # ЛК > Подписки > Заголовок "Настройки подписки"
    INPUT_EMAIL_IN_TAB_SUBSCRIBES = (By.CSS_SELECTOR, 'div.top-form input#EMAIL')  # ЛК > Подписки > Поле "Ваш e-mail"
    CHECKBOX_RUB_1_IN_TAB_SUBSCRIBES = (By.XPATH, '(//span[text()="Первая рассылка"])')  # ЛК > Подписки > Блок "Рубрики подписки" > Первая рассылка
    CHECKED_CHECKBOX_RUB_1_IN_TAB_SUBSCRIBES = (By.CSS_SELECTOR, 'div.form-group input#rub_1')  # ЛК > Подписки > "квадратик" первого чекбокса
    CHECKBOX_RUB_2_IN_TAB_SUBSCRIBES = (By.XPATH, '(//span[text()="Новости магазина"])')  # ЛК > Подписки > Блок "Рубрики подписки" > Новости магазина
    RADIOBUTTON_1_IN_TAB_SUBSCRIBES = (By.XPATH, '(//span[text()="Текст"])')  # ЛК > Подписки > Блок "Пред.формат" > Текст
    RADIOBUTTON_2_IN_TAB_SUBSCRIBES = (By.XPATH, '(//span[text()="HTML"])')  # ЛК > Подписки > Блок "Пред.формат" > HTML
    BTN_ADD_IN_TAB_SUBSCRIBES = (By.CSS_SELECTOR, 'div.form-footer input[value="Добавить"]')  # ЛК > Подписки > Кнопка "Добавить"
    BTN_SAVE_IN_TAB_SUBSCRIBES = (By.CSS_SELECTOR, 'div.form-footer input[value="Изменить"]')  # ЛК > Подписки > Кнопка "Изменить"
    BTN_RESET_IN_TAB_SUBSCRIBES = (By.CSS_SELECTOR, 'div.form-footer input[value="Сброс"]')  # ЛК > Подписки > Кнопка "Сбросить"
    ERROR_MSG_IN_TAB_SUBSCRIBES = (By.CSS_SELECTOR, 'div.right_block div.alert-danger')  # ЛК > Подписки > Клик по "Добавить" не выбрав рубрику подписки (Необходимо указать хотя бы одну рубрику подписки.)
                                                                                         # ЛК > Подписки > Клик по "Добавить", указав некорректную почту (Указан неверный адрес подписки)
                                                                                         # ЛК > Подписки > Клик по "Добавить", указав уже используемую в рассылке почту (Адрес подписки уже существует. Пожалуйста, укажите другой адрес.)
    MSG_AFTER_CLICK_BTN_ADD = (By.XPATH, '(//div[text()="На адрес подписки выслан код подтверждения."])')  # ЛК > Подписки > Сообщение после успешной подписки
    BLOCK_1_AFTER_SUCCESS_SUBSCRIBE = (By.CSS_SELECTOR, 'div.right_block div.confirmation-block')  # ЛК > Подписки > Блок "Подтверждение подписки" после успешной подписки
    TITLE_BLOCK_1_AFTER_SUCCESS_SUBSCRIBE = (By.XPATH, '(//h4[text()="Подтверждение подписки"])')  # ЛК > Подписки > Заголовок "Подтверждение подписки"
    BLOCK_2_AFTER_SUCCESS_SUBSCRIBE = (By.CSS_SELECTOR, 'div.right_block div.status-block')  # ЛК > Подписки > Блок "Состояние подписки" после успешной подписки
    TITLE_BLOCK_2_AFTER_SUCCESS_SUBSCRIBE = (By.XPATH, '(//h4[text()="Состояние подписки"])')  # ЛК > Подписки > Заголовок "Состояние подписки"

    # ==================================================================================================================
    # ЛК > ТАБ "ПОМОЩЬ" :
    # ==================================================================================================================
    DESCRIPTION_IN_HELP_TAB = (By.CSS_SELECTOR, 'div.right_block div.text_before_items')  # Помощь > Блок с описанием
    TAB_QUESTION_DOST = (By.XPATH, '//div[contains(@class, "tab")]//a[text()="Вопросы о доставке"]')  # Помощь > Таб "Вопросы о доставке"
    DIV_SAMOVYVOZ = (By.XPATH, '(//div[contains(@class, "faq-accordion__item")]//div[@data-toggle="collapse"])[1]')  # Таб "Вопросы о доставке" > Возможен ли самовывоз заказанного товара?
    DETAILS_DIV_SAMOVYVOZ = (By.XPATH, '(//div[contains(@class, "accordion-body")]//div[@class="faq-accordion__detail-text"])[1]')  # Таб "Вопросы о доставке" > Возможен ли самовывоз заказанного товара? > Содержание внутри раскрытого блока
    DIV_DOSTAVKA = (By.XPATH, '(//div[contains(@class, "faq-accordion__item")]//div[@data-toggle="collapse"])[2]')  # Таб "Вопросы о доставке" > Как осуществляется доставка по России?
    DETAILS_DIV_DOSTAVKA = (By.XPATH, '(//div[contains(@class, "accordion-body")]//div[@class="faq-accordion__detail-text"])[2]')  # Таб "Вопросы о доставке" > Как осуществляется доставка по России? > Содержание внутри раскрытого блока
    TAB_QUESTION_VOZVR = (By.XPATH, '//div[contains(@class, "tab")]//a[text()="Вопросы по возврату"]')  # Помощь > Таб "Вопросы по возврату"
    DIV_USL_VOZVRATA = (By.XPATH, '(//div[contains(@class, "faq-accordion__item")]//div[@data-toggle="collapse"])[3]')  # Таб "Вопросы по возврату" > При каких условиях возможен возврат товара?
    DETAILS_DIV_USL_VOZVRATA = (By.XPATH, '(//div[contains(@class, "accordion-body")]//div[@class="faq-accordion__detail-text"])[3]')  # Таб "Вопросы по возврату" > При каких условиях возможен возврат товара? > Содержание внутри раскрытого блока
    DIV_VOZVRAT_TOVARA = (By.XPATH, '(//div[contains(@class, "faq-accordion__item")]//div[@data-toggle="collapse"])[4]')  # Таб "Вопросы по возврату" > Какой товар подлежит возврату?
    DETAILS_DIV_VOZVRAT_TOVARA = (By.XPATH, '(//div[contains(@class, "accordion-body")]//div[@class="faq-accordion__detail-text"])[4]')  # Таб "Вопросы по возврату" > Какой товар подлежит возврату? > Содержание внутри раскрытого блока
    TAB_QUESTION_OBSH = (By.XPATH, '//div[contains(@class, "tab")]//a[text()="Общие вопросы"]')  # Помощь > Таб "Общие вопросы"
    DIV_OPLATA_ZAKAZA = (By.XPATH, '(//div[contains(@class, "faq-accordion__item")]//div[@data-toggle="collapse"])[5]')  # Таб "Общие вопросы" > Как можно оплатить заказ?
    DETAILS_DIV_OPLATA_ZAKAZA = (By.XPATH, '(//div[contains(@class, "accordion-body")]//div[@class="faq-accordion__detail-text"])[5]')  # Таб "Общие вопросы" > Как можно оплатить заказ? > Содержание внутри раскрытого блока
    DIV_OFORM_ZAKAZA = (By.XPATH, '(//div[contains(@class, "faq-accordion__item")]//div[@data-toggle="collapse"])[6]')  # Таб "Общие вопросы" > Как оформить заказ?
    DETAILS_DIV_OFORM_ZAKAZA = (By.XPATH, '(//div[contains(@class, "accordion-body")]//div[@class="faq-accordion__detail-text"])[6]')  # Таб "Общие вопросы" > Как оформить заказ? > Содержание внутри раскрытого блока

    # ==================================================================================================================
    # ЛК > ТАБ "ПОМОЩЬ" > МОДАЛКА "ЗАДАТЬ ВОПРОС" :
    # ==================================================================================================================
    BLOCK_ASK_QUESTION = (By.CSS_SELECTOR, 'div.rounded-x div.order-info-block')  # Помощь > Табы "Вопросы о доставке/возврату/общие" > Блок "Задать вопрос"
    BTN_WRITE_QUESTION = (By.CSS_SELECTOR, 'div.rounded-x span[data-name="question"]')  # Помощь > Блок "Задать вопрос" > Кнопка "Написать сообщение"