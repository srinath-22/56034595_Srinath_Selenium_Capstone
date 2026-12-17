from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def get_title(self):
        return self.driver.title

    def are_required_links_present(self):
        manager = self.wait.until(
            EC.presence_of_element_located(self.MANAGER_LINK)
        )
        new_customer = self.wait.until(
            EC.presence_of_element_located(self.NEW_CUSTOMER_LINK)
        )
        return manager.is_displayed() and new_customer.is_displayed()
