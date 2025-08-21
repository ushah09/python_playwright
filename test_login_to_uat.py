import pytest
from playwright.sync_api import sync_playwright
from pages.base_page import BasePage

USERNAME = "qa_automation_wse_admin"
PASSWORD = "automation1"

@pytest.mark.parametrize("username,password", [(USERNAME, PASSWORD)])
def test_login_to_uat(username, password):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        base_page = BasePage(page)
        base_page.login_to_uat(username, password)
        # If we reach here, login was successful
        assert page.is_visible('text=Data & Tools')
        browser.close()
