def test_login_page_ui_elements(login_page):
    assert login_page.is_login_ui_present(), (
        "One or more login page elements (UserID, Password, LOGIN, RESET) are missing."
    )
