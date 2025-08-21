import pytest
from utils.base_page import BasePage
from utils.pdf_helper import extract_pdf_text, extract_benefit_details

def test_life_event_enrollment(page):
    base = BasePage(page)
    # Step 1: Login
    base.goto('https://benefits.plansourcetest.com/')
    base.fill_textbox('textbox', 'Username', 'ushah')
    base.fill_textbox('textbox', 'Password', 'Savi@2027')
    base.click('button', 'Login')
    base.expect_visible('link', 'Client Search')
    # Step 2: Search and select client 'Berkshire'
    base.type_and_submit('input[placeholder="Search By Client"]', 'Berkshire')
    base.wait_for_selector('text=Berkshire Health Systems')
    base.click_by_selector('text=Berkshire Health Systems')
    # Step 3: Search for employee 'Jamal not 35 WITT'
    base.click('button', 'Find an Employee')
    base.type_and_submit('input[placeholder*="Employee"]', 'Jamal not 35 WITT')
    base.wait_for_selector('text=Jamal not 35 WITT')
    base.click_by_selector('text=Jamal not 35 WITT')
    # Step 4: Create a life event (Birth)
    base.click('link', 'Create a New Life Event')
    base.click_by_selector('option[value="Birth"]')
    base.click('button', 'Continue')
    # Step 5: Enrol into benefits and complete enrolment
    base.click('button', 'Enroll')
    base.click('button', 'Complete Enrollment')

# Example usage in your test (replace with actual test logic)
def test_validate_pdf_confirmation():
    pdf_path = '/var/folders/n4/fhdx5r3x3773jn8rzxps7hcw0000gn/T/playwright-mcp-output/2025-06-23T06-46-06.259Z/confirmation.pdf'
    pdf_text = extract_pdf_text(pdf_path)
    details = extract_benefit_details(pdf_text)
    assert details['employee_name'] == 'Jamal not 35 WITT'
    assert 'Alex Smith' in details.get('dependents', [])
    assert details['per_pay_period'] == '0.00'  # Update as needed
