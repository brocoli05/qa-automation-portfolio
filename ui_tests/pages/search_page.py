from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SearchPage:
    """
    Page Object Model for the Artwork Gallery search page.
    Encapsulates all interactions with /search route.
    """

    URL = "https://my-app-omega-roan-51.vercel.app/search"

    # Locators
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='text']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ARTWORK_CARDS = (By.CSS_SELECTOR, ".artwork-card, [data-testid='artwork-card']")
    NO_RESULTS_MSG = (By.CSS_SELECTOR, ".no-results, [data-testid='no-results']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)
        return self

    def search(self, keyword):
        self.wait.until(
            EC.presence_of_element_located(self.SEARCH_INPUT)
        )
        field = self.driver.find_element(*self.SEARCH_INPUT)
        field.clear()
        field.send_keys(keyword)
        self.driver.find_element(*self.SEARCH_BUTTON).click()
        return self

    def get_results(self):
        try:
            self.wait.until(
                EC.presence_of_all_elements_located(self.ARTWORK_CARDS)
            )
            return self.driver.find_elements(*self.ARTWORK_CARDS)
        except Exception:
            return []

    def get_current_url(self):
        return self.driver.current_url
