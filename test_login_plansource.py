import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from tests.base_test import BaseTest

class TestLoginPlanSource(BaseTest):
    def test_login_to_plansource(self, page):
        login_page=LoginPage(page)
        org_info = self.org_info("organizations.qa_automation_decisioniq_hsa")
        login_page.login(org_info.admin_username, org_info.admin_password)


