import pytest
from ui_tests.pages.login_page import LoginPage
from ui_tests.pages.search_page import SearchPage

BASE_URL = "https://my-app-omega-roan-51.vercel.app"

# Test credentials (matches existing Cypress tests)
VALID_USERNAME = "abc"
VALID_PASSWORD = "abc"
INVALID_USERNAME = "!!!"
INVALID_PASSWORD = "wrongpassword"


@pytest.mark.ui
class TestProtectedRoutes:
    """Verify unauthenticated users cannot access protected pages."""

    @pytest.mark.smoke
    def test_search_page_redirects_unauthenticated_user(self, driver):
        driver.get(f"{BASE_URL}/search")
        assert "login" in driver.current_url

    @pytest.mark.smoke
    def test_favourites_page_redirects_unauthenticated_user(self, driver):
        driver.get(f"{BASE_URL}/favourites")
        assert "login" in driver.current_url


@pytest.mark.ui
class TestLoginFlow:
    """Tests for authentication flow using Page Object Model."""

    @pytest.mark.smoke
    def test_valid_credentials_redirect_to_favourites(self, driver):
        LoginPage(driver).open().login(VALID_USERNAME, VALID_PASSWORD)
        assert "favourites" in driver.current_url

    def test_invalid_username_stays_on_login(self, driver):
        LoginPage(driver).open().login(INVALID_USERNAME, INVALID_PASSWORD)
        assert "login" in driver.current_url

    @pytest.mark.negative
    def test_special_characters_in_username_rejected(self, driver):
        LoginPage(driver).open().login("!@#$%", VALID_PASSWORD)
        assert "login" in driver.current_url

    @pytest.mark.negative
    def test_empty_credentials_stay_on_login(self, driver):
        LoginPage(driver).open().login("", "")
        assert "login" in driver.current_url

    def test_login_page_loads_successfully(self, driver):
        page = LoginPage(driver)
        page.open()
        assert "login" in driver.current_url

    def test_login_page_has_username_field(self, driver):
        from selenium.webdriver.common.by import By
        LoginPage(driver).open()
        field = driver.find_element(By.ID, "userName")
        assert field.is_displayed()

    def test_login_page_has_password_field(self, driver):
        from selenium.webdriver.common.by import By
        LoginPage(driver).open()
        field = driver.find_element(By.ID, "password")
        assert field.is_displayed()
