# test_select_qa_automation_wse.py

"""
Test to select the checkbox for 'QA Automation WSE' in the Work Status Events list in PlanSource UAT.
Assumes the WSE has already been created and is visible in the list.
"""

import pytest
from pages.login_page import LoginPage
from pages.wse_page import WSEPage
import re
from utils import database_helpers
from utils import config_setup

config = config_setup.config()
ADMIN_USERNAME = config['admin_username'] if 'admin_username' in config else config['root_username']
ADMIN_PASSWORD = config['admin_password'] if 'admin_password' in config else config['root_password']
BASE_URL = config['base_urls']['benefits']

@pytest.mark.parametrize("wse_label", ["QA Automation WSE"])
def test_select_qa_automation_wse_checkbox(page, wse_label):
    login_page = LoginPage(page)
    login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)
    wse_page = WSEPage(page)
    wse_page.navigate_to_wse()
    # Step 8: Find the row with the label and select its checkbox using locator API
    row = page.locator('tr', has=page.locator(f'text="{wse_label}"')).first
    checkbox = row.locator('input[type="checkbox"]').first
    checkbox.check()
    # Step 9: Assert checkbox is checked
    assert checkbox.is_checked()
    # Click Action menu and Run Now
    action_menu = row.locator('text=more_vert').first
    action_menu.click()
    page.click('text=Run Now')
    # Wait for job to finish using WSEPage
    wse_page.wait_for_wse_job_to_complete(timeout=150)
    # Validate job type name
    job_id = re.findall(r'\d+', wse_page.get_job_id())[0]
    job_type_name = database_helpers.get_job_type_name_by_job_id(job_id, expected_job_type="Work Status Event V2")
    assert job_type_name == "Work Status Event V2", f"Job type name mismatch: {job_type_name}"
    # Validate lookup code
    expected_job_look_up_code_name = "work_status_event_v2"
    lookup_code = database_helpers.get_job_type_lookup_code_by_job_id(job_id)
    assert lookup_code == expected_job_look_up_code_name, f"Lookup code mismatch: {lookup_code}"
