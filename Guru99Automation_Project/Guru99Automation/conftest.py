import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utilities.config_reader import ConfigReader
from Pages.login_page import LoginPage
from Utilities.excel_utils import ExcelUtils


@pytest.fixture
def driver():
    browser = ConfigReader.get_browser().lower()

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--start-maximized")
        browser_driver = webdriver.Chrome(options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--start-maximized")
        browser_driver = webdriver.Edge(options=options)
    else:
        raise ValueError(
            f"Unsupported BROWSER '{browser}'. Use 'chrome' or 'edge' in config.env."
        )

    browser_driver.implicitly_wait(5)
    yield browser_driver
    browser_driver.quit()


@pytest.fixture
def login_page(driver):
    driver.get(ConfigReader.get_base_url())
    return LoginPage(driver)


@pytest.fixture
def authenticated_driver(driver):
    driver.get(ConfigReader.get_base_url())
    username, password = ExcelUtils.get_login_credentials()
    page = LoginPage(driver)
    page.login(username, password)
    WebDriverWait(driver, 10).until(
        EC.title_contains("Manager Home")  # Wait for the manager home page title
    )
    return driver
