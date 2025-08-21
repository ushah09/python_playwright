from pages.login_page import LoginPage
import requests
from pages.base_page import BasePage


class EnrollmentLumosBasePage(BasePage):
    LOOKS_GOOD_CONTINUE_BUTTON = "id=benefits-continue-button"
    BENEFIT_BACK_BUTTON = "xpath=//a[text()='Back']"
    LETS_CONTINUE_BUTTON = "xpath=//button[@id='enrollment-continue-button']"

    def __init__(self, page):
        self.page = page

    def click_looks_good_continue(self):
        self.click_element(self.LOOKS_GOOD_CONTINUE_BUTTON)

    def click_benefit_back(self):
        self.click_element(self.BENEFIT_BACK_BUTTON)

    def switch_benefit_types(self, benefit_type):
        self.click_element(how='xpath', path=f"//button[contains(normalize-space(), '{benefit_type}')]")

    def switch_headers(self, header):
        self.click_element(how='xpath', path=f"//span[contains(text(),'{header}')]")

    def click_lets_continue_button(self, timeout=30000):
        """
        Waits for the 'Let's Continue' button to be visible and enabled, then clicks it using base page helpers.
        """
        selector = self.LETS_CONTINUE_BUTTON if hasattr(self, 'LETS_CONTINUE_BUTTON') else "xpath=//button[@id='enrollment-continue-button']"
        self.wait_for_elements_to_be_displayed(selector=selector, timeout=timeout)
        self.wait_for_element_to_be_clickable(selector=selector, timeout=timeout)
        self.click_element(selector=selector)

    def login_employee(self, added_employee, ajax=False, mobile=False):
        login_page = LoginPage(self.page)
        new_password = 'automation1'
        emp_formatted_dob = f"{added_employee['birthdate'][5:7]}/{added_employee['birthdate'][8:]}/{added_employee['birthdate'][0:4]}"
        # Navigate to the URL from master config before login
        # url = self.master_config()['base_urls']['benefits'] if 'base_urls' in self.master_config() else self.master_config().get('url')
        # self.page.goto(url)
        login_page.goto()
        login_page.recover_password_as_any(
            added_employee['user_name'],
            added_employee['last_name'],
            emp_formatted_dob,
            added_employee['ssn'],
            new_password
        )
        login_page.login(added_employee['user_name'], new_password)

    def lets_continue_button_on_different_pages(self, my_profile_upload=False, my_profile=False, my_family=False,
                                                benefits=False, financial=False, benefit_details=False, decision_iq=False, add_your_contribution=False, olive_advisor=False):
        pages = {
            'my_profile_upload': "//h1[text()='Choose Your Profile Picture']",
            'my_profile': "//h1[text()='Manage My Information']",
            'my_family': "//h1[text()='Manage My Family']",
            'benefits': "//span[text()='Select Your Benefits']",
            "financial": "//h2[text()='financial']",
            "benefit_details": "//h1[text()='Benefit Details']",
            "decision_iq":"//h1[text()='Introducing DecisionIQ']",
            "add_your_contribution":"//span[text()='Add Your Contributions']",
            "olive_advisor": "//h1[text()='Introducing Olive Advisor']"
        }
        # Map argument names to their values
        arg_values = {
            'my_profile_upload': my_profile_upload,
            'my_profile': my_profile,
            'my_family': my_family,
            'benefits': benefits,
            'financial': financial,
            'benefit_details': benefit_details,
            'decision_iq': decision_iq,
            'add_your_contribution': add_your_contribution,
            'olive_advisor': olive_advisor
        }
        for page, xpath in pages.items():
            if arg_values.get(page):
                try:
                    self.wait_for_elements_to_be_displayed(f"xpath={xpath}", timeout=60000)
                    self.click_lets_continue_button()
                except Exception:
                    print(f"Element with xpath {xpath} not found on page {page}. Continuing to next page.")

    def click_and_scroll(self, selector):
        """
        Scrolls to the element and clicks it using Playwright-native helpers from base page.
        Accepts a selector (XPath or CSS). Waits for visibility, scrolls, and clicks.
        """
        self.wait_for_elements_to_be_displayed(selector=selector, timeout=20000)
        el = self.page.query_selector(selector) if not selector.startswith('xpath=') else self.page.query_selector(selector)
        if el is None:
            raise Exception(f"Element not found for selector: {selector}")
        self.scroll_into_view(el)
        self.page.wait_for_timeout(1000)
        self.click_element(element=el)

    def handle_input_fields(self, how=None, path=None, value=None):
        el = self.get_web_elements(how=how, path=path, ajax=False)
        self.scroll_to_js(element=el)
        el.fill(value)
        self.page.evaluate("el => el.dispatchEvent(new Event('change'))", el)

    def check_for_element_displayed(self, by_locator, field, timeout=40):
        try:
            self.page.wait_for_selector(by_locator, timeout=timeout*1000)
        except Exception:
            raise Exception(f"Error: {field}  is not displayed on the UI")

    def handle_redirection_and_validate(self, employee_page_url, name, admin_to_employee=False,
                                        employee_to_admin=False):
        session = requests.Session()
        response = session.get(employee_page_url)
        current_url = self.get_current_url()
        if admin_to_employee and f"stage-employee-portal.plansource.com/{name}/" not in current_url:
            print("Admin to employee redirection failed")
        if employee_to_admin and current_url != employee_page_url:
            print("Employee to Admin page redirection failed")

    def click_enrollment_link_lumos(self, enrollment_type):
        self.click_element(how='xpath', path=f"//a[text()='{enrollment_type}']")
        self.switch_to_new_window(main_window=True, sleep=3)

