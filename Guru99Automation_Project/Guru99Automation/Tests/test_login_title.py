from Utilities.config_reader import ConfigReader


def test_login_page_title(login_page):
    expected_title = ConfigReader.get_login_page_title()
    assert login_page.get_title() == expected_title
