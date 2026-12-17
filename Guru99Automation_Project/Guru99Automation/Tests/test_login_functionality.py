from Pages.home_page import HomePage
from Utilities.excel_utils import ExcelUtils


def test_successful_login(driver, login_page):
    username, password = ExcelUtils.get_login_credentials()

    login_page.enter_username(username)
    login_page.enter_password(password)

    # Programmatically validate that the UserID field was populated.
    assert login_page.get_entered_username() == username

    login_page.click_login()

    # Successful traversal to the manager home page.
    home_page = HomePage(driver)
    assert home_page.get_title(), "Login did not navigate to a page with a title."
    assert "Manager" in home_page.get_title(), (
        f"Expected manager home page after login, got: {home_page.get_title()}"
    )
