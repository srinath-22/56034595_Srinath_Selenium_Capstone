from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def get_title(self):
        return self.driver.title

    def is_login_ui_present(self):
        elements = [
            self.USER_ID,
            self.PASSWORD,
            self.LOGIN_BUTTON,
            self.RESET_BUTTON,
        ]
        return all(
            self.wait.until(EC.presence_of_element_located(locator)).is_displayed()
            for locator in elements
        )

    def enter_username(self, username):
        field = self.wait.until(EC.visibility_of_element_located(self.USER_ID))
        field.clear()
        field.send_keys(username)

    def enter_password(self, password):
        field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD))
        field.clear()
        field.send_keys(password)

    def get_entered_username(self):
        return self.driver.find_element(*self.USER_ID).get_attribute("value")

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
