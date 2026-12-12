from selenium.webdriver.common.by import By


class LocatorsForSearchPage:
    """ Локаторы элементов страницы с результатами поиска """

    # Страница с результатами поиска :
    TITLE_ON_PAGE_RESULTS = (By.CSS_SELECTOR, 'div.topic h1#pagetitle')
