from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """
    Page Object Model for the Artwork Gallery login page.
    Encapsulates all interactions with /login route.
    """

    URL = "https://my-app-omega-roan-51.vercel.app/login"

    # Locators
    USERNAME_INPUT = (By.ID, "userName")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message, [role='alert']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        """Navigate to login page and wait for username input to load."""
        self.driver.get(self.URL)
        self.wait.until(
            EC.presence_of_element_located(self.USERNAME_INPUT)
        )
        return self

    def enter_username(self, username):
        field = self.driver.find_element(*self.USERNAME_INPUT)
        field.clear()
        field.send_keys(username)
        return self

    def enter_password(self, password):
        field = self.driver.find_element(*self.PASSWORD_INPUT)
        field.clear()
        field.send_keys(password)
        return self

    def submit(self):
        self.driver.find_element(*self.PASSWORD_INPUT).submit()
        return self

    def login(self, username, password):
        """Full login flow: enter credentials and submit."""
        return (
            self.enter_username(username)
                .enter_password(password)
                .submit()
        )

    def get_current_url(self):
        return self.driver.current_url
