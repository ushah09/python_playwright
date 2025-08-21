import pytest
from playwright.sync_api import sync_playwright
import re

@pytest.mark.parametrize("username,password", [("ushah", "Savi@2027")])
def test_life_event_birth_enrollment(username, password):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Step 1: Login
        page.goto("https://benefits.plansourcetest.com/")
        page.get_by_role('textbox', name='Username').fill(username)
        page.get_by_role('textbox', name='Password').fill(password)
        page.get_by_role('button', name='Login').click()
        page.wait_for_load_state('networkidle')

        # Step 2: Search and select client Berkshire Health Systems
        page.get_by_role('combobox', name='Search By Client').fill('Berkshire Health Systems')
        page.wait_for_timeout(2000)  # Wait for search results to appear
        page.get_by_role('row', name=re.compile('Berkshire Health Systems', re.I)).click()
        page.wait_for_load_state('networkidle')

        # Step 3: Search for employee
        page.fill('input[placeholder*="Search"]', "Jamal not 35 WITT")
        page.press('input[placeholder*="Search"]', 'Enter')
        page.wait_for_timeout(2000)

        # Step 4: Click on employee row
        page.click('text=Jamal not 35 WITT')
        page.wait_for_load_state('networkidle')

        # Step 5: Create a life event
        page.click('button:has-text("Create a Life Event")')
        page.wait_for_selector('select[name="lifeEventType"]')
        page.select_option('select[name="lifeEventType"]', label="Birth")
        page.click('button:has-text("Continue")')
        page.wait_for_load_state('networkidle')

        # Step 6: Enroll into benefits
        page.click('button:has-text("Enroll into Benefits")')
        page.wait_for_load_state('networkidle')

        # Step 7: Complete enrollment
        page.click('button:has-text("Complete Enrollment")')
        page.wait_for_load_state('networkidle')

        # Optionally, assert for success message
        assert page.is_visible('text=Enrollment Complete')

        context.close()
        browser.close()
