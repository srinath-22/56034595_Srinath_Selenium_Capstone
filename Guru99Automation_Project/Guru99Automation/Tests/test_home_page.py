from Utilities.config_reader import ConfigReader
from Pages.home_page import HomePage


def test_home_page_title(authenticated_driver):
    home_page = HomePage(authenticated_driver)
    expected_title = ConfigReader.get_home_page_title()
    assert home_page.get_title() == expected_title


def test_home_page_required_links(authenticated_driver):
    home_page = HomePage(authenticated_driver)
    assert home_page.are_required_links_present(), (
        "Manager and/or New Customer link is missing from the home page."
    )
