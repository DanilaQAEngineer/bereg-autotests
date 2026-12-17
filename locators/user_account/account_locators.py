from selenium.webdriver.common.by import By


class LocatorsForAccount:
    """ Локаторы для личного кабинета """

    # ==================================================================================================================
    # БОКОВОЕ МЕНЮ С РАЗДЕЛАМИ ЛК :
    # ==================================================================================================================
    TAB_PERSONAL_CABINET = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/index.php"]')  # Мой кабинет
    TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/private/"]')  # Личные данные
    TAB_PERSONAL_CHECK = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/account/"]')  # Личный счёт
    TAB_ORDERS = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/orders/"]')  # Заказы
    TAB_PROFILE_ORDERS = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/profiles/"]')  # Профили заказов
    TAB_SUBSCRIBES = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/subscribe/"]')  # Подписки
    TAB_FAVORITE_CARDS = (By.CSS_SELECTOR, 'div.left_block a[href="/personal/favorite/"')  # Избранные товары
    TAB_HELP = (By.CSS_SELECTOR, 'div.left_block a[href="/help/faq/"]')  # Помощь
    BTN_EXIT = (By.XPATH, '(//*[@class="dark_link top-level-link rounded-x  link-with-flag"])[8]')  # Выйти из ЛК

    #    Заголовки:
    BREADCRUMBS_IN_USER_ACCOUNT = (By.CSS_SELECTOR, 'div#navigation div.breadcrumbs')
    TITLE_IN_TAB = (By.CSS_SELECTOR, 'div.main div.page-top-info h1[id="pagetitle"]')  # Заголовок в табах кабинет

    #    Хлебные крошки:  (нужен для возврата в ЛК, т.к. в некоторых табах непонятно куда редиректит (не в пределах ЛК))
    BREADCRUMBS_PERSONAL_CABINET = (By.CSS_SELECTOR, 'div.cowl a[title="Личный кабинет"]')

    # ==================================================================================================================
    # ТАБ "ИЗБРАННЫЕ ТОВАРЫ" :
    # ==================================================================================================================
    CARDS_IN_FAVORITE_TAB = (By.CSS_SELECTOR, 'div.catalog-block div.catalog-item')
    TEXT_EMPTY_PAGE_IN_FAVORITE_TAB = (By.CSS_SELECTOR, 'div.cabinte-page div.alert-success')  # Избранные товары > Текстовка на странице пустого раздела

    BTN_CLEAR_IN_FAVORITE_TAB = (By.CSS_SELECTOR, 'div.topic div.js_clear_favorits')  # Избранные товары > Кнопка "Очистить"

    # ==================================================================================================================
    # ТАБ "ЗАКАЗЫ" :
    # ==================================================================================================================
    TEXT_EMPTY_PAGE_ORDERS = (By.CSS_SELECTOR, 'div.cabinte-page div.alert-warning')  # Заказы > Текстовка на странице пустого раздела (когда по фильтрам нет результатов)
    DROPDOWN_STATUS_ORDER = (By.CSS_SELECTOR, 'div.content-md div[data-name="by_status"]')  # Дропдаун "Статус заказа"
    SELECT_STATUS_BY_OTMENA = (By.XPATH, '(//span[text()="Отменен"])[1]')  # Дропдаун "Статус заказа" > Отменен
    SELECT_STATUS_BY_VYPOLNEN = (By.XPATH, '(//span[text()="Выполнен"])[1]')  # Дропдаун "Статус заказа" > Отменен
    DROPDOWN_STATUS_PAYMENT = (By.CSS_SELECTOR, 'div.content-md div[data-name="by_payed"]')  # Дропдаун "Статус оплаты"
    SELECT_STATUS_BY_DONT_PAYMENT = (By.XPATH, '(//span[text()="Не оплачен"])[1]')  # Дропдаун "Статус оплаты" > Отменен
    DROPDOWN_PERIOD = (By.CSS_SELECTOR, 'div.content-md div[data-name="by_year"]')  # Дропдаун "Период"(//span[text()="2026"])[1]
    SELECT_2026_PERIOD = (By.XPATH, '(//span[text()="2026"])[1]')  # Дропдаун "Период" > 2026
    CHECK_MESSAGE_IN_EMPTY_PAGE = (By.CSS_SELECTOR, 'div.personal__block div.alert-warning')  # Заказы > Текстовка на странице пустого раздела
    CHECK_ORDER_STATUS = (By.CSS_SELECTOR, 'div.orders__order__wrapper div.order__status__value')  # Заказы > арточка заказа > Поле "Статус"

    ORDER_CARD = (By.CSS_SELECTOR, 'div.personal__block--orders a.item-link-absolute')  # Карточка заказа (для перехода внутрь заказа)
    BTN_REPEAT_ORDER = (By.CSS_SELECTOR, 'div.orders__order__body-right a.btn-default')  # Заказы > Кнопка "Повторить заказ" (может падать, возможно, придётся XPATH юзать)
    #    Карточка заказа:
    BTN_REPEAT_IN_ORDER = (By.CSS_SELECTOR, 'div.order-pane__col a.btn-transparent-border')  # Заказы > Кнопка "Повторить заказ" (в самом заказе)
    BTN_ASK_QUESTION = (By.CSS_SELECTOR, 'div.topic a.order__ask-question')  # Заказы > Кнопка "Задать вопрос" (в самом заказе)

    # ==================================================================================================================
    # ТАБ "ЛИЧНЫЕ ДАННЫЕ" :
    # ==================================================================================================================
    INPUT_NAME_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body input#NAME')  # ЛК > Личные данные > Поле "ФИО"
    INPUT_EMAIL_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body input#EMAIL')  # ЛК > Личные данные > Поле "E-mail"
    INPUT_PHONE_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body input#PERSONAL_PHONE')  # ЛК > Личные данные > Поле "Телефон"

    ERROR_INPUT_NAME_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body label#NAME-error')  # ЛК > Личные данные > Ошибка "This field is required." под полем "ФИО"
    ERROR_INPUT_EMAIL_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body label#EMAIL-error')  # ЛК > Личные данные > Ошибка "This field is required." под полем "E-mail"
    ERROR_INPUT_PHONE_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-body label#PERSONAL_PHONE-error')  # ЛК > Личные данные > Ошибка "This field is required." под полем "Телефон"

    BTN_SAVE_IN_TAB_PERSONAL_DATA = (By.CSS_SELECTOR, 'div.form-footer button[name="save"]')  # ЛК > Личные данные > Кнопка "Сохранить изменения"

    MSG_AFTER_SAVING_NEW_DATA = (By.CSS_SELECTOR, 'div.cabinte-page div.alert-success')  # ЛК > Личные данные > Сообщение "Изменения сохранены" после редактирования данных

    # ==================================================================================================================
    # ТАБ "ПОДПИСКИ" :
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
    # ТАБ "ПОМОЩЬ" :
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
    # ТАБ "ПОМОЩЬ" > МОДАЛКА "ЗАДАТЬ ВОПРОС" :
    # ==================================================================================================================
    BLOCK_ASK_QUESTION = (By.CSS_SELECTOR, 'div.rounded-x div.order-info-block')  # Помощь > Табы "Вопросы о доставке/возврату/общие" > Блок "Задать вопрос"
    BTN_WRITE_QUESTION = (By.CSS_SELECTOR, 'div.rounded-x span[data-name="question"]')  # Помощь > Блок "Задать вопрос" > Кнопка "Написать сообщение"
    TITLE_IN_MODAL_ASK_QUESTION = (By.CSS_SELECTOR, 'div.scrollbar div.title')  # Помощь > Блок "Задать вопрос" > Модалка "Задать вопрос" > Заговок
    INPUT_NAME_IN_MODAL_ASK_QUESTION = (By.CSS_SELECTOR, 'div.form-body input#POPUP_NAME')  # Помощь > Блок "Задать вопрос" > Модалка "Задать вопрос" > Поле "Ваше имя"
    INPUT_PHONE_IN_MODAL_ASK_QUESTION = (By.CSS_SELECTOR, 'div.form-body input#POPUP_PHONE')  # Помощь > Блок "Задать вопрос" > Модалка "Задать вопрос" > Поле "Телефон"
    INPUT_EMAIL_IN_MODAL_ASK_QUESTION = (By.CSS_SELECTOR, 'div.form-body input#POPUP_EMAIL')  # Помощь > Блок "Задать вопрос" > Модалка "Задать вопрос" > Поле "E-Mail"
    INPUT_INTERESTING_TOVAR_IN_MODAL_ASK_QUESTION = (By.CSS_SELECTOR, 'div.form-body input#POPUP_NEED_PRODUCT')  # Помощь > Блок "Задать вопрос" > Модалка "Задать вопрос" > Поле "Интересующий товар/услуга"
    INPUT_MESSAGE_IN_MODAL_ASK_QUESTION = (By.CSS_SELECTOR, 'div.form-body textarea#POPUP_MESSAGE')  # Помощь > Блок "Задать вопрос" > Модалка "Задать вопрос" > Поле "Сообщение"
    CHECKBOX_IN_MODAL_ASK_QUESTION = (By.XPATH, '//span[text()="Продолжая, вы соглашаетесь с "]')  # Помощь > Блок "Задать вопрос" > Модалка "Задать вопрос" > Чекбокс "Продолжая, вы соглашаетесь с..."
    CHECK_VALUE_CHECBOX_IN_MODAL_ASK_QUESTION = (By.CSS_SELECTOR, 'div.form-body input#licenses_popup_4')  # Помощь > Блок "Задать вопрос" > Модалка "Задать вопрос" > Чекбокс "Продолжая, вы соглашаетесь с..." > (проверяем наличие флажка)
    BTN_SEND_IN_MODAL_ASK_QUESTION = (By.CSS_SELECTOR, 'div.form-footer input.btn')  # Помощь > Блок "Задать вопрос" > Модалка "Задать вопрос" > Кнопка "Отправить"