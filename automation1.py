import pytest
from playwright.sync_api import sync_playwright

def test_life_event_enrollment_jackieo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        # Step 1: Login as Jackieo Acostaf
        page.goto("https://partner-dev-benefits.plansource.com/")
        page.fill('input[name="username"]', "Jackieo Acostaf")
        page.fill('input[name="password"]', "<PASSWORD>")  # Replace with actual password
        page.click('button:has-text("Login")')
        page.wait_for_url("**/broker/up/portal")

        # Step 2: Create and start new life event (customize selectors as needed)
        # Example navigation:
        # page.click('text="Employee Search"')
        # page.fill('input[placeholder="Find an employee"]', "Jackieo Acostaf")
        # page.click('text="Jackieo Acostaf"')
        # page.click('text="Create Life Event"')
        # page.click('text="Start Life Event"')

        # Step 3: Add family member
        # page.click('text="Add Family Member"')
        # page.fill('input[name="firstName"]', "<FirstName>")
        # page.fill('input[name="lastName"]', "<LastName>")
        # page.click('button:has-text("Save")')

        # Step 4: Enroll in all available benefits
        # for benefit in page.query_selector_all('text="Enroll"'):
        #     benefit.click()
        #     page.click('button:has-text("Update Cart")')
        #     # Complete e-signature if prompted
        #     if page.is_visible('text="E-signature"'):
        #         page.check('input[type="checkbox"]')
        #         page.click('button:has-text("Confirm")')
        # page.click('text="Review and Checkout"')
        # page.click('button:has-text("Checkout")')

        browser.close()
