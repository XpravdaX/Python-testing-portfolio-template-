import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from page_objects.login_page import LoginPage

class TestLogin:
    @pytest.fixture(scope="function")
    def setup(self):
        """Настройка драйвера перед каждым тестом"""
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")  # для CI/CD
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        driver.maximize_window()
        driver.get("https://example.com/login")
        
        yield driver
        driver.quit()
    
    def test_successful_login(self, setup):
        """Тест успешного входа в систему"""
        driver = setup
        login_page = LoginPage(driver)
        
        login_page.login("valid_user", "valid_password")
        
        assert login_page.is_login_successful(), "Login failed!"
    
    def test_invalid_credentials(self, setup):
        """Тест с неверными учетными данными"""
        driver = setup
        login_page = LoginPage(driver)
        
        login_page.login("invalid_user", "wrong_password")
        
        error_message = login_page.get_error_message()
        assert "Invalid credentials" in error_message, \
            f"Expected error message not found. Got: {error_message}"
    
    @pytest.mark.parametrize("username,password", [
        ("", "password123"),
        ("user@test.com", ""),
        ("", "")
    ])
    def test_empty_fields(self, setup, username, password):
        """Тест с пустыми полями (параметризованный тест)"""
        driver = setup
        login_page = LoginPage(driver)
        
        login_page.login(username, password)
        
        assert not login_page.is_login_successful(), \
            "Login should fail with empty fields"