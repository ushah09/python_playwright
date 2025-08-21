import random
import re
import time
from faker import Faker
from datetime import datetime, timedelta
from faker import Faker
from pages.enrollment_lumos.enrollment_lumos_base_page import EnrollmentLumosBasePage


class EnrollmentLumosBenefitsPlansPage(EnrollmentLumosBasePage):

    EDIT_INFO_BUTTON = "xpath=//button[@id='edit-profile']"
    LOOKS_GOOD_CONTINUE_BUTTON = "id=benefits-continue-button"
    SAVE_BUTTON = "id=profile-edit-drawer_save"
    AVATAR_SAVE_BUTTON = "id=dependent-avatar-save-btn"
    ADD_FAMILY_MEMBER = "id=add-family-member-btn"
    FAMILY_MEMBER_GENDER = "xpath=//select[@name='gender']"
    FAMILY_MEMBER_RELATIONSHIP = "id=relationship_code-lbl"
    BIRTHDATE_FIELD = "id=birthdate"
    GET_STARTED_BUTTON = "xpath=//*[contains(text(),'Get Started') or contains(text(),'Continue Enrollment')]"
    GET_STARTED_FOR_ENROLLMENT = "xpath=//*[contains(text(),'Get Started With Enrollment') or contains(text(),'Continue Enrollment')]"
    CHANGE_BUTTON = "id=change-btn"
    UPLOAD_PICTURE_DONE_BUTTON = "xpath=//button[text()='Done']"
    UPLOAD_FAMILY_PICTURE = "id=upload-family-picture"
    FAMILY_IMAGE_SAVE_BUTTON = "id=family-disply-picture-drawer-save-btn"
    SKIP_FOR_NOW = "id=skip-button"
    LETS_CONTINUE = "id=enrollment-continue-button"
    EDIT_AVATAR = "id=profile-avatar-edit-button"
    REMOVE_BUTTON = "xpath=//i[@class='ph-outlined ph ph-trash']"
    EDIT_BUTTON = "xpath=//button[@data-testid='edit-family-member-btn']"
    CONFIRM = "xpath=//button[contains(text(),'Confirm')]"
    DECLINE_COVERAGE = "xpath=//button[@id='decline-button']"
    MAXIMIZE_CONTRIBUTION = "xpath=//button[@id='maximize']"
    ANNUAL_AND_PER_PAY_PERSONAL_CONTRIBUTION = "xpath=//input[@id='personal-contribution']"
    CREATE_NEW_BENEFICIARY_BUTTON = "xpath=//button[@id='create-new-beneficiary-btn']"
    BENEFICIARY_NAME_TEXT_FIELD = "xpath=//input[@id='name']"
    BENEFICIARY_RELATIONSHIP = "xpath=//input[@id='relationship']"
    ALLOCATION_TEXT_FIELD = "xpath=//input[@id='allocation']"
    ALLOCATION_TEXT_FIELD_EXISTING = "xpath=//input[@name='allocation']"
    ADD_BENEFICIARY_SAVE_BUTTON = "xpath=//span[text()='Save']/parent::button"
    REMOVE_BENEFICIARY = "xpath=//span[contains(text(),'Remove')]/parent::button"
    EDIT_BENEFICIARY = "xpath=//div[@class='select-wrap']/input"
    CREATE_NEW_BENEFICIARY_SAVE_BUTTON = "xpath=//button[@id='create-new-beneficiary-drawer_save']"
    CHECKOUT = "xpath=//button[@id='checkout']"
    CHECKOUT_CONFIRM = "xpath=//button[@id='confirm-review_primary']"
    IMAGE_UPLOAD = "xpath=//label[@for='profile-picture-input']"
    LIVES_AT_HOME = "xpath=//*[@id='lives_at_home']/following-sibling::label"
    SIN = "id=sin"
    AGREE_BUTTON = "xpath=//span[text()='Agree']"
    CONTINUE_BUTTON = "xpath=//span[text()='Continue']"
    SAVE_FAMILY_ADD_BUTTON = "id=addFamilyDetailsDrawer_submit"
    OTHER_BUTTON= "id=other_btn"
    LIFE_EVENT_SEARCH_BAR = "id=life-event-search"
    CREATE_LIFE_EVENT = "id=create-life-event"
    EE_LUMPSUM = "xpath=//input[@id='ee-lump-sum']"
    BEFORE_YOU_GET_STARTED_BUTTON = "xpath=//button[@id='start-enrollment-btn']"
    HAMBURGER_MENU = "id=main-nav-trigger"
    GET_USERNAME = "xpath=//div[@data-testid='displayPicturePaper']/following-sibling::p"
    FILL_USERNAME = "xpath=//input[@name='simple_search_criteria']"
    LIFE_EVENT_REQUEST = "xpath=//a[text()='Life Event: Birth']"
    LIFE_EVENT_ACCEPT_BUTTON = "xpath=//button[@id='btn_save']"
    LOOKS_GOOD_CONTINUE = "id=elect-volume"
    BACK_BUTTON = "xpath=//a[text()='Back']"
    CONFIRM_BUTTON = "xpath=//span[text()='Confirm']"
    LIFE_EVENT_BUTTON = "xpath=//div//child::ps-button-tuner//child::button[@id='start-life-event-button']"

    def __init__(self, page):
        super().__init__(page)
        self.page = page

    def check_terms_of_use_for_software_application(self):
        terms_selector = "xpath=//h1[text()='Terms of Use']"
        checkbox_selector = "xpath=//*[@id='terms-of-use-checkbox']/following-sibling::label/span"
        self.wait_for_elements_to_be_displayed(selector=terms_selector)
        self.scroll_to_bottom()
        self.click_element(selector=checkbox_selector)
        self.click_element(selector=self.AGREE_BUTTON)
    
    def get_started_on_new_home_page(self):
        """
        Clicks the 'Get Started' or 'Continue Enrollment' button on the new home page using Playwright-native helpers.
        """
        self.wait_for_elements_to_be_displayed(selector=self.GET_STARTED_BUTTON, timeout=20000)
        self.scroll_to_bottom()
        self.click_element(self.GET_STARTED_BUTTON)

    def before_you_get_started_button(self):
        """
        Clicks the 'Before You Get Started' button if present, using Playwright-native helpers.
        """
        try:
            self.wait_for_elements_to_be_displayed(selector=self.BEFORE_YOU_GET_STARTED_BUTTON, timeout=5000)
            self.click_element(self.BEFORE_YOU_GET_STARTED_BUTTON)
        except Exception as e:
            print(f"'Before You Get Started' button not present or not clickable: {e}")
            pass  # Button not present, continue gracefully

    def get_started_button(self, employee=True):
        def element_is_present(selector, timeout=40000):
            try:
                self.page.wait_for_selector(selector, timeout=timeout)
                return True
            except Exception:
                return False
        def wait_and_click(xpath, timeout=10000):
            try:
                self.page.wait_for_selector(f"xpath={xpath}", timeout=timeout)
                self.page.locator(f"xpath={xpath}").click()
            except Exception:
                print(f"Element with xpath '{xpath}' not found within {timeout/1000} seconds.")
        if employee:
            self.scroll_to_bottom()
            if not element_is_present(f"xpath={self.GET_STARTED_FOR_ENROLLMENT[1]}"):
                wait_and_click("//span[contains(text(),'Go to My Enrollment Options')]")
            else:
                self.click_element(self.GET_STARTED_FOR_ENROLLMENT, ajax=False)
            wait_and_click("//div[@data-testid='bottom-navigation']")
            wait_and_click("//*[contains(text(), 'Looks Good, Continue')]")
            wait_and_click("//span[contains(text(),'Get Started')]")
        else:
            try:
                self.page.wait_for_selector(f"xpath={self.GET_STARTED_FOR_ENROLLMENT[1]}", timeout=40000)
                self.click_element(self.GET_STARTED_FOR_ENROLLMENT, ajax=False)
            except Exception:
                print("Continuing to next page.")

    def edit_profile_next(self, profile_edit=False, profile_field=None, edit_avatar=False):
        profile_field = profile_field or {}
        if profile_edit:
            self.click_element(self.EDIT_INFO_BUTTON, ajax=False)
            self.switch_to_popup()
            for key, value in profile_field.items():
                el = self.page.locator(f"id={key}").first
                tag = el.evaluate("el => el.tagName.toLowerCase()")
                if tag == "select":
                    el.select_option(label=value)
                else:
                    el.click()
                    el.fill(value)
            save = self.page.locator(f"id={self.SAVE_BUTTON[1]}").first
            self.scroll_into_view(element=save)
            self.click_element(self.SAVE_BUTTON, ajax=False)
        elif edit_avatar:
            self.click_element(self.EDIT_AVATAR, ajax=False)
            self.click_element(self.CHANGE_BUTTON, ajax=False)
            self.upload_profile_image()
        time.sleep(10)
        self.click_lets_continue_button()

    def upload_profile_image(self):
        document = get_file_from_import_testing_folder("invalid_app_icon_app_details_jpg.jpg")
        file_input = self.page.locator("xpath=//label[@for='profile-picture-input']/input").first
        file_input.set_input_files(document)
        self.click_element(self.UPLOAD_PICTURE_DONE_BUTTON, ajax=False)
        self.click_lets_continue_button()

    def enroll_into_benefits(self, benefits, e_signature=False, password=None, survey_popup=False, get_dependents_name=False, enrollment='NH', check=True, code=None, pre_plan_hook=None, post_plan_hook=None):
        """
        Playwright-native automation for enrolling into benefits. Uses base page helpers and robust selectors.
        Refactored for readability, error handling, hooks, and flexible plan support.
        :param benefits: dict of benefit types and plans
        :param e_signature: whether to handle e-signature
        :param password: password for e-signature
        :param survey_popup: handle survey popup
        :param get_dependents_name: return dependent names if True
        :param enrollment: enrollment type (NH, OE, LE)
        :param check: whether to check for benefit type presence
        :param code: optional code for URL refresh (not used in Playwright)
        :param pre_plan_hook: optional callback before each plan
        :param post_plan_hook: optional callback after each plan
        """
        def _wait_for_benefit_type(benefit_type):
            xpath = f"(//h2[text()='{benefit_type}'])[2]"
            try:
                if check:
                    self.page.wait_for_selector(f"xpath={xpath}", timeout=50000)
                return True
            except Exception as e:
                print(f"Error: {benefit_type} Benefit Type not found on the UI. {e}")
                return False

        def _find_and_click_benefit_action(benefit, enrollment):
            self.page.wait_for_timeout(5000)
            by_locator = f"xpath=//strong[contains(text(), '{benefit}')] | //span[text()='{benefit}']/../../..//ps-button-tuner/button"
            try:
                self.page.wait_for_selector(by_locator, timeout=5000)
                self.page.wait_for_timeout(1000)
                self.click_and_scroll(by_locator)
                return True
            except Exception as e:
                print(f"Benefit action button not found for {benefit}: {e}")
                try:
                    self.page.wait_for_selector(f"xpath=//h1[text()='{benefit}']", timeout=10000)
                except Exception:
                    self.click_element(self.BACK_BUTTON)
                    self.click_and_scroll(by_locator)
                return False

        def _handle_plan(plan, benefit, plan_name, dependents, volume):
            if pre_plan_hook:
                pre_plan_hook(plan)
            # Survey questions
            if isinstance(plan.get(benefit), list):
                self.answer_survey_questions(plan[benefit], questionnaire_section=False)
                return
            # Dependents
            if dependents is not None:
                self.page.wait_for_timeout(1000)
                self.click_dependents(dependents)
            # Decline
            if plan_name == "Decline":
                self.scroll_to_bottom()
                self.click_element(self.DECLINE_COVERAGE)
                return
            # Coverage dropdown
            if self.short_check_for_displayed_elements(selector=f"xpath=//*[contains(text(), '{plan_name}')]/ancestor::div[2]//*[@id='coverage-amount']"):
                self.handle_plan_selection_coverage_dropdown(plan_name, volume)
            # Action button
            el_list = self.get_web_elements(how='xpath',
                path=f"//*[contains(text(), '{plan_name}')]/parent::div/following-sibling::div//span[contains(text(),'Looks Good, Continue') or contains(text(),'Choose Plan')] | //*[contains(text(), '{plan_name}')]/parent::div/following-sibling::div//button[contains(text(),'Looks Good, Continue') or contains(text(),'Choose Plan')]"
            )
            if not el_list:
                print(f"No action button found for plan: {plan_name}")
                return
            el = el_list[0]
            self.scroll_to_js(el)
            self.page.wait_for_timeout(2000)
            self.click_element(element=el)
            if post_plan_hook:
                post_plan_hook(plan)

        flag = True
        dependent_names = ''
        while benefits:
            for benefit_type, present_benefit_plans in benefits.items():
                if not _wait_for_benefit_type(benefit_type):
                    continue
                break
            else:
                break  # No benefit_type found, exit loop
            for plan in present_benefit_plans:
                benefit = list(plan.keys())[0]
                plan_name = plan.get(benefit, None)
                dependents = plan.get('dependents', None)
                volume = plan.get('volume', None)
                if get_dependents_name:
                    names = self.get_elements_text(selector=f"xpath=//h3[text()='Family Covered']/following-sibling::button/div/following-sibling::label/p")
                    return names
                _find_and_click_benefit_action(benefit, enrollment)
                _handle_plan(plan, benefit, plan_name, dependents, volume)
                if e_signature:
                    flag = self.e_signature_password_and_checkbox(number=1, password=password)
            if survey_popup:
                return
            del benefits[benefit_type]
            if get_dependents_name:
                return dependent_names
        if e_signature:
            return flag

    def select_avatar(self, skip=False, lets_continue=False, save=False):
        self.page.wait_for_selector("xpath=//div[@data-testid='avatarListIcon']", timeout=30000)
        choose_avatar = self.page.query_selector_all("xpath=//div[@data-testid='avatarListIcon']")
        choose_skin_tone = self.page.query_selector_all("xpath=//span[text()='Choose Skin Tone']/parent::div//button")
        choose_hair_color = self.page.query_selector_all("xpath=//span[text()='Choose Hair Color']/parent::div//button")
        choose_shirt_color = self.page.query_selector_all("xpath=//span[text()='Choose Shirt Color']/parent::div//button")

        # Randomly select an avatar
        random.choice(choose_avatar).click()
        random.choice(choose_skin_tone).click()
        self.scroll_to_bottom()
        random.choice(choose_hair_color).click()
        random.choice(choose_shirt_color).click()
        if skip:
            self.click_element(self.SKIP_FOR_NOW)
        elif lets_continue:
            self.click_element(self.LETS_CONTINUE)
        elif save:
            self.click_element(self.AVATAR_SAVE_BUTTON)
        self.click_lets_continue_button()

    def family_edit_next(self, family_member_name=None, family_field_details={}):
        self.page.locator(f"xpath=//h5[text()='{family_member_name}']//parent::div/following-sibling::div//button[@id='edit-family-member-btn']").click()
        for key, value in family_field_details.items():
            dropdown_el = self.page.locator("xpath=//select[contains(@class,'form-control')]")
            class_attr = dropdown_el.get_attribute("class")
            if class_attr and "dropdown" in class_attr:
                self.page.locator(f"//input[@id='{key}']").fill(value)
            else:
                self.page.locator(f"id={key}").fill(value)
            self.page.locator(f"id={self.SAVE_BUTTON[1]}").click()
        self.page.locator(self.LETS_CONTINUE).click()

    def upload_family_image(self):
        self.page.locator(self.UPLOAD_FAMILY_PICTURE).click()
        # Replace with actual file path or helper if needed
        document = "test_data/invalid_app_icon_app_details_jpg.jpg"
        self.page.set_input_files("xpath=//label[@for='profile-picture-input']/input", document)
        self.page.locator(self.UPLOAD_PICTURE_DONE_BUTTON).click()
        self.page.locator(self.FAMILY_IMAGE_SAVE_BUTTON).click()

    def click_dependents(self, add_or_remove_family):
        if add_or_remove_family:
            for i in add_or_remove_family:
                try:
                    self.page.locator(f"xpath=(//label//p[contains(text(),'{i}')])[1]").click()
                except Exception:
                    raise Exception(f"Error: {add_or_remove_family[i]} not found on the UI.")
        else:
            return

    def handle_plan_selection_coverage_dropdown(self, plan_name, volume):
        coverage_xpath = f"xpath=//*[contains(text(), '{plan_name}')]/ancestor::div[2]//*[@id='coverage-amount']"
        if volume is not None:
            self.click_and_scroll(coverage_xpath)
            self.page.locator(f"xpath=//*[contains(text(), '{plan_name}')]/ancestor::div[2]//span[contains(text(),'{volume}')]").click()
        else:
            el = self.page.locator(coverage_xpath)
            if el.is_visible():
                self.click_and_scroll(coverage_xpath)
                self.page.locator(f"xpath=(//*[contains(text(), '{plan_name}')]/ancestor::div[2]//span)[1]").click()

    '''
    Surveys can be of type Height, Text, Number, Date, Radio Button, Checkbox
    Note - For Checkbox, the answer should be a list of values to be selected,
    For Height, the answer should be two values(answer1 and answer2), one for feet and one for inches
    and the rest of the types, the answer should be a single value
    '''
    def answer_survey_questions(self, surveys, questionnaire_section=True, popup=None,
                                survey_outside_survey_category=False, password=None, e_signature=False):
        if questionnaire_section:
            by_locator = "xpath=//h1[text()='Complete My Profile']"
            self.wait_for_elements_to_be_displayed(selector=by_locator, timeout=5000)

        def handle_input(xpath, answer):
            el = self.get_web_element(xpath)
            self.scroll_into_view(element=el)
            el.click()
            el.fill(str(answer))

        if survey_outside_survey_category:
            xpath = f"xpath=(//*[contains(text(), '{surveys[0]['name']}')]/ancestor::*[3]//button | (//button[@id='change_plan_{surveys[0]['plan_id']}'])[1])"
            el = self.get_web_element(xpath)
            self.scroll_into_view(element=el)
            el.click()

        for index, survey in enumerate(surveys):
            xpath = f"xpath=//*[contains(text(), '{survey['question']}')]/ancestor::*[1]//input"
            if survey['type'] in ['text', 'number', 'date']:
                handle_input(xpath, survey['answer'])
            elif survey['type'] == 'radio-button':
                radio_xpath = f"{xpath}[contains(@value, '{survey['answer']}')]/following-sibling::label"
                el = self.get_web_element(radio_xpath)
                self.scroll_into_view(element=el)
                el.click()
            elif survey['type'] == 'checkbox':
                for i in survey['answer']:
                    label_xpath = f"{xpath}[@value= '{i}']/following-sibling::label[1]"
                    el_label = self.get_web_element(label_xpath)
                    self.scroll_into_view(element=el_label)
                    el_label.click()
            elif survey['type'] == 'height':
                handle_input(f'({xpath})[1]', survey['answer1'])
                handle_input(f'({xpath})[2]', survey['answer2'])
            elif survey['type'] == 'follow-up':
                for i in range(survey["total_no_of_questions"]):
                    xpath_questions = f"xpath=//*[contains(text(), '{survey['question'][i]}')]/ancestor::*[1]//input"
                    checkbox_xpath = f"{xpath_questions}[contains(@value, '{survey['answer'][i]}')]/following-sibling::label"
                    el_follow_up = self.get_web_element(checkbox_xpath)
                    self.scroll_into_view(element=el_follow_up)
                    el_follow_up.click()

        if popup is None:
            button = self.get_web_element("xpath=//button[@id='enrollment-continue-button']")
            self.page.evaluate("el => el.removeAttribute('disabled')", button)
            self.click_lets_continue_button()
        elif popup:
            self.click_element(selector="xpath=//span[contains(text(),'save')]")

        if self.element_displayed(self.LOOKS_GOOD_CONTINUE_BUTTON):
            self.click_element(self.LOOKS_GOOD_CONTINUE_BUTTON)

        if e_signature:
            return self.e_signature_password_and_checkbox(number=len(surveys), password=password)

    def enroll_hsa_benefit(self, benefit=None, maximize_contribution=False, type_of_contribution=None, ee_lumpsum=False, ee_lumpsum_value=None):
        self.click_element(how='xpath', path=f"//h3[contains(text()='{benefit}')]/parent::div//button[contains(text(),'Change') or contains(text(),'Explore')]", ajax=False)
        self.click_element(how='xpath', path=f"//label[@for='{type_of_contribution}' and @class='radio-label']", ajax=False)
        if maximize_contribution:
            self.click_element(self.MAXIMIZE_CONTRIBUTION, ajax=False)
        if ee_lumpsum:
            el = self.get_web_element(self.EE_LUMPSUM)
            el.click()
            el.fill(ee_lumpsum_value)
        self.wait_for_elements_to_be_displayed(self.ANNUAL_AND_PER_PAY_PERSONAL_CONTRIBUTION)
        hsa_plans_cost = self.get_element_attribute(self.ANNUAL_AND_PER_PAY_PERSONAL_CONTRIBUTION, attribute='value')
        self.click_element(self.LOOKS_GOOD_CONTINUE_BUTTON, ajax=False)
        return hsa_plans_cost

    def add_existing_new_remove_edit_beneficiary(self, benefit, add=None, existing=None, new=None, remove=None,
                                                 edit=None, complete=None):
        if True in add.values():
            if 'primary' in add.keys():
                add_beneficiary_el = self.get_web_elements("xpath",
                                                           f"(//h6[text()='{benefit}']/ancestor::div/parent::div/following-sibling::div/following-sibling::div/div/ps-button-tuner[@label=' + Add Beneficiary '])[1]",
                                                           ajax=False)
                self.scroll_to_js(add_beneficiary_el)
                self.click_element(element=add_beneficiary_el, ajax=False)
                self.click_element(how='xpath', path="(//button[@id='dialog_header_close'])[2]", ajax=False)
                self.click_element(element=add_beneficiary_el, ajax=False)
            elif 'secondary' in add.keys():
                add_beneficiary_el = self.get_web_elements("xpath",
                                                           f"(//h6[text()='{benefit}']/ancestor::div/parent::div/following-sibling::div/following-sibling::div/div/ps-button-tuner[@label=' + Add Beneficiary '])[1],",
                                                           ajax=False)
                self.scroll_to_js(add_beneficiary_el)
                self.click_element(element=add_beneficiary_el, ajax=False)

            percent = existing[1] if existing else new[2]
            if existing:
                beneficiary_name = existing[0]
                if self.elements_displayed(how="xpath", path=f"//p[text()='{beneficiary_name}']/parent::div",
                                           ajax=False):
                    self.click_element(how="xpath",
                                       path=f"//p[text()='{beneficiary_name}']/parent::div/following-sibling::div//label",
                                       ajax=False)
                    el = self.get_web_element(by_locator=self.ALLOCATION_TEXT_FIELD_EXISTING)
                    self.scroll_to_js(element=el)
                    self.fill_out_text_field(self.ALLOCATION_TEXT_FIELD_EXISTING, percent)
                    self.click_element(self.ADD_BENEFICIARY_SAVE_BUTTON, ajax=False)
            elif new:
                name = new[0]
                relationship = new[1]
                self.click_element(self.CREATE_NEW_BENEFICIARY_BUTTON, ajax=False)
                self.fill_out_text_field(self.BENEFICIARY_NAME_TEXT_FIELD, name)
                self.fill_out_text_field(self.BENEFICIARY_RELATIONSHIP, relationship)
                self.fill_out_text_field(self.ALLOCATION_TEXT_FIELD, percent)
                self.click_element(self.CREATE_NEW_BENEFICIARY_SAVE_BUTTON, ajax=False)

        if edit:
            el = self.get_web_element(by_locator=self.EDIT_BENEFICIARY)
            self.click_element(element=el, ajax=False)
            el.fill(list(edit.values())[0])
            self.click_element(how='xpath', path="//p[contains(text(),'Primary Beneficiaries')]", ajax=False)

        if remove:
            self.wait_for_elements_to_be_displayed(by_locator=self.REMOVE_BENEFICIARY)
            self.click_element(by_locator=self.REMOVE_BENEFICIARY, ajax=False)
            self.click_element(how='xpath', path="//button[text()[normalize-space() = 'Confirm']]", ajax=False)

        text = ''
        if remove == None:
            self.page.wait_for_timeout(3)
            if 'primary' in add.keys():
                text = self.get_elements_text(how='xpath',
                                              path=f"//h6[text()='{benefit}']/ancestor::div/parent::div/following-sibling::div/following-sibling::div/div/div[@data-testid='total-allocation'][1]",
                                              ajax=False)
            elif 'secondary' in add.keys():
                text = self.get_elements_text(how='xpath',
                                              path=f"//h6[text()='{benefit}']/ancestor::div/parent::div/following-sibling::div/following-sibling::div/div/div[@data-testid='total-allocation'][2]",
                                              ajax=False)
        if complete:
            path = "//span[contains(text(),'Looks Good, Continue')]/parent::button"
            self.wait_for_elements_to_be_displayed(how='xpath', path=path)
            self.click_element(how='xpath', path=path, ajax=False)
        return text

    def validate_beneficiary_card_and_click(self, expected_text, click=False):
        path = "//h6[text()='Add Your Beneficiaries']/parent::div/following-sibling::div//h6"
        text = []
        text.append(self.get_elements_text(how='xpath', path="//h6[text()='Add Your Beneficiaries']", ajax=False)[0])
        for i in range(1, 4):
            text.append(self.get_elements_text(how='xpath', path=f"(//h6[text()='Add Your Beneficiaries']/parent::div/following-sibling::div//h6)[{i}]", ajax=False)[0])
        if click:
            el = self.get_web_elements(how='xpath', path="//p[contains(text(),'Protect your')]", ajax=False)
            self.scroll_to_js(element=el)
            self.click_element(element=el, ajax=False)
        if expected_text != text:
            return False
        return True

    def checkout(self):
        self.click_element(self.CHECKOUT)
        self.wait_for_elements_to_be_displayed(selector=self.CHECKOUT_CONFIRM)
        self.click_element(self.CHECKOUT_CONFIRM)
        self.page.wait_for_timeout(5)

    def click_looks_good_continue(self):
        self.click_element(self.LOOKS_GOOD_CONTINUE)

   

    def fill_with_username(self, value):
        self.click_element_using_js(xpath="//input[@name='simple_search_criteria']")
        self.fill_out_text_field_no_locator(how='xpath', path="//input[@name='simple_search_criteria']", value=f"{value}")
        self.page.wait_for_timeout(2)
        self.send_key_to_text_field(self.FILL_USERNAME, "Enter")

    def validate_benefits_in_benefits_page(self, expected_result=None):
        by_locator = "xpath=//h1[text()='Select Your Benefits']"
        try:
            self.page.wait_for_selector(by_locator, timeout=10000)
            path = f"//h1[text()='Select Your Benefits']/parent::div//h2/parent::div//h3"
            benefit_names = self.get_elements_text(how='xpath', path=path, ajax=False)
            assert benefit_names == expected_result, "Benefit names do not match expected result"
            return "Benefits are displayed correctly"
        except AssertionError as e:
            print(f"Error: {str(e)}")
            raise

    def validate_dependents_in_current_benefits_page(self, expected_result=None):
        by_locator = "xpath=//h1[text()='My Current Benefits']"
        try:
            self.page.wait_for_selector(by_locator, timeout=10000)
            path = f"//h1[contains(text(),'My Current Benefits')]/parent::div/child::div/child::div/following-sibling::div/child::div/child::button/child::div/child::div/following-sibling::div"
            dependent_names = self.get_elements_text(how='xpath', path=path, ajax=False)
            assert dependent_names != expected_result, "Dependent names match expected result"
            return "Dependents are not displayed correctly"
        except AssertionError as e:
            print(f"Error: {str(e)}")
            raise

    def e_signature_password_and_checkbox(self, number, password):
        for i in range(number, 0, -1):
            path = f"(//h2[text()='Provide E-Signature']/parent::div/following-sibling::div//input)[{i}]"
            confirm_button_path = f"(//span[text()='Confirm'])[{i}]"
            type_attr = self.get_elements_attribute(how='xpath', path=path, attribute='type', ajax=False)[0]
            if type_attr == 'password':
                el = self.get_web_elements(how="xpath", path=path, ajax=False)[0]
                el.click()
                el.fill(password)
                self.click_element_using_js(xpath=confirm_button_path)
                self.page.wait_for_timeout(3)
                if self.get_elements_text(how='xpath', path="//div[contains(text(),'E-signature is invalid. Password is incorrect')]", ajax=False):
                    self.click_element_using_js(xpath="//a[contains(text(),'Back')]")
                    return False
            if type_attr == 'checkbox':
                el = self.get_web_elements(how="xpath", path=path, ajax=False)[0]
                el.click()
                self.click_element_using_js(xpath=confirm_button_path)
                self.page.wait_for_timeout(3)
        return True

    def family_add_next(self, add_family_member=False, relationship_list=None, family_details=None, avatar=False,
                        maximum_age=18, remove=False):
        """
        Adds family members using Playwright and base page helpers. Uses selectors defined in the class.
        """
        fake = Faker()

        def fill_family_details(details):
            for key, value in details.items():
                selector = f"id={key}"
                self.scroll_to_and_fill_out_text_field(value, selector=selector)

        def select_gender_and_relationship(relationship):
            # Gender
            gender_options = ["Male", "Female"]
            gender = random.choice(gender_options)
            gender_el = self.page.locator(self.FAMILY_MEMBER_GENDER).first
            self.scroll_into_view(element=gender_el)
            self.page.select_option(self.FAMILY_MEMBER_GENDER, label=gender)
            # Relationship
            relationship_el = self.page.locator(self.FAMILY_MEMBER_RELATIONSHIP).first
            self.scroll_into_view(element=relationship_el)
            self.page.select_option(self.FAMILY_MEMBER_RELATIONSHIP, label=relationship)

        def fill_birthdate(relationship, maximum_age, fake):
            if relationship == "Spouse":
                # Age between 18 and 80
                age = random.randint(18, 80)
                birthdate = (datetime.today() - timedelta(days=age*365 + random.randint(0, 364))).strftime('%Y-%m-%d')
            elif relationship == 'Child':
                # Age between 0 and 17
                age = random.randint(0, 17)
                birthdate = (datetime.today() - timedelta(days=age*365 + random.randint(0, 364))).strftime('%Y-%m-%d')
            else:
                # Age between 1 and maximum_age
                age = random.randint(1, maximum_age)
                birthdate = (datetime.today() - timedelta(days=age*365 + random.randint(0, 364))).strftime('%Y-%m-%d')
            self.fill_out_text_field_date_picker(selector=self.BIRTHDATE_FIELD, value=birthdate)

        if add_family_member:
            for i, relationship in enumerate(relationship_list):
                # Click 'Add Family Member' button
                self.click_element(self.ADD_FAMILY_MEMBER)
                self.switch_to_popup()
                # Optionally handle avatar upload/selection
                if avatar:
                    self.select_avatar(save=True)
                # Fill out family details
                fill_family_details(family_details[i])
                select_gender_and_relationship(relationship)
                fill_birthdate(relationship, maximum_age, fake)
                # Click 'Lives at Home' checkbox
                lives_at_home_el = self.page.locator(self.LIVES_AT_HOME).first
                self.scroll_into_view(element=lives_at_home_el)
                self.click_element(self.LIVES_AT_HOME)
                # Click 'Save' button
                save_btn_el = self.page.locator(self.SAVE_FAMILY_ADD_BUTTON).first
                self.scroll_into_view(element=save_btn_el)
                self.click_element(self.SAVE_FAMILY_ADD_BUTTON)
                self.switch_to_popup(main_window=True)
                # Optionally, wait for the new family member card to appear
                full_name = f"{family_details[i]['first_name']} {family_details[i]['last_name']}"
                card_xpath = f"//div[@data-testid='enrollment-family-member-card']//div[text()='{full_name}'] | //div[@data-testid='enrollment-family-member-card']//h5[text()='{full_name}']"
                self.wait_for_elements_to_be_displayed(selector=f"xpath={card_xpath}", timeout=40000)
        elif remove:
            self.remove_dependents()
        self.page.wait_for_timeout(3000)
        self.lets_continue_button_on_different_pages(my_family=True)

    def add_family_member_flow(self, relationship_list, family_details, avatar=False, maximum_age=18):
        """
        Automates adding family members using Playwright and base page helpers.
        Ensures robust, maintainable, Playwright-native automation using only selectors from the class and base page helpers.
        """
        fake = Faker()
        for i, relationship in enumerate(relationship_list):
            # Click 'Add Family Member' button
            self.wait_for_elements_to_be_displayed(selector=self.ADD_FAMILY_MEMBER)
            self.click_element(self.ADD_FAMILY_MEMBER)
            # Optionally handle avatar upload/selection
            if avatar:
                self.select_avatar(save=True)
            # Fill out family details
            for key, value in family_details[i].items():
                selector = f"id={key}"
                try:
                    self.wait_for_elements_to_be_displayed(selector=selector, timeout=5000)
                    el = self.get_web_element(selector)
                    if el and el.is_enabled() and el.is_visible():
                        self.scroll_into_view(element=el)
                        el.click()
                        el.fill('')  # Clear any existing value
                        el.type(str(value))
                    else:
                        print(f"Element for {key} is not enabled or not visible, skipping.")
                except Exception as e:
                    print(f"Element for {key} not found or not interactable: {e}")
            # Select gender   
            gender_options = ["Male", "Female"]
            gender = random.choice(gender_options)
            gender_el = self.get_web_element(self.FAMILY_MEMBER_GENDER)
            self.scroll_into_view(element=gender_el)
            self.page.select_option(self.FAMILY_MEMBER_GENDER, label=gender)
            # Select relationship
            relationship_el = self.get_web_element(self.FAMILY_MEMBER_RELATIONSHIP)
            self.scroll_into_view(element=relationship_el)
            self.page.select_option(self.FAMILY_MEMBER_RELATIONSHIP, label=relationship)
            # Fill birthdate in MMDDYYYY format using Playwright-native methods
            if relationship == "Spouse":
                age = random.randint(18, 80)
                birthdate = (datetime.today() - timedelta(days=age*365 + random.randint(0, 364))).strftime('%m%d%Y')
            elif relationship == 'Child':
                age = random.randint(0, 17)
                birthdate = (datetime.today() - timedelta(days=age*365 + random.randint(0, 364))).strftime('%m%d%Y')
            else:
                age = random.randint(1, maximum_age)
                birthdate = (datetime.today() - timedelta(days=age*365 + random.randint(0, 364))).strftime('%m%d%Y')

            birthdate_el = self.get_web_element(self.BIRTHDATE_FIELD)
            self.scroll_into_view(element=birthdate_el)
            birthdate_el.click()
            birthdate_el.fill('')  # Clear any existing value
            birthdate_el.type(birthdate, delay=1000)  # Type the new value in MMDDYYYY format
            birthdate_el.press('Escape')  # Close any date picker popup if needed

            # Click 'Lives at Home' checkbox
            lives_at_home_el = self.get_web_element(self.LIVES_AT_HOME)
            self.scroll_into_view(element=lives_at_home_el)
            self.click_element(self.LIVES_AT_HOME)
            # Click 'Save' button
            save_btn_el = self.get_web_element(self.SAVE_FAMILY_ADD_BUTTON)
            self.scroll_into_view(element=save_btn_el)
            self.click_element(self.SAVE_FAMILY_ADD_BUTTON)
            # Wait for the new family member card to appear
            full_name = f"{family_details[i]['first_name']} {family_details[i]['last_name']}"
            # card_xpath = f"//div[@data-testid='enrollment-family-member-card']//div[text()='{full_name}'] | //div[@data-testid='enrollment-family-member-card']//h5[text()='{full_name}']"
            # self.wait_for_elements_to_be_displayed(selector=f"xpath={card_xpath}", timeout=40000)
        # Click 'Let's Continue' button
        self.click_lets_continue_button()

    def validate_review_and_checkout_page(self, health=False, employer_paid=False, life_and_disability=False, other_benefits=False):
        """
        Playwright-native: Validates the review and checkout page for selected benefit categories.
        Returns a cleaned dict of benefit details.
        """
        review_details = {}
        by_locator = "xpath=//h1[text()='Review']"
        # Wait for the Review page to appear (try up to 5 times)
        for _ in range(5):
            try:
                self.page.wait_for_selector(by_locator, timeout=5000)
                break
            except Exception:
                pass
        if health:
            review_details['Health'] = self.get_benefit_details('Health')
        if employer_paid:
            review_details['Employer-Paid'] = self.get_benefit_details('Employer-Paid')
        if life_and_disability:
            review_details['Life and Disability'] = self.get_benefit_details('Life and Disability')
        if other_benefits:
            review_details['Other Benefits'] = self.get_benefit_details('Other Benefits')
        # Clean up plan names
        cleaned_data = {
            category: {key.replace('Plan Name\n', '').strip(): value for key, value in plans.items()}
            for category, plans in review_details.items()
        }
        return cleaned_data

    def get_benefit_details(self, benefit_type):
        """
        Playwright-native: Extracts plan names and costs for a given benefit type from the review page.
        Returns a dict of plan name -> cost.
        """
        review_details = {}
        by_locator = f"xpath=(//h2[text()='{benefit_type}'])[2]"
        try:
            self.page.wait_for_selector(by_locator, timeout=20000)
        except Exception:
            raise Exception(f"Error: {benefit_type} Cost is not displayed on the UI")
        xpath = f"//h2[text()='{benefit_type}']/parent::div[@class='category-header']/following-sibling::div"
        plan_elements = self.get_web_elements(how='xpath', path=xpath)
        for i in range(1, len(plan_elements)+1):
            # Declined coverage
            if self.element_displayed(selector=f"({xpath})[{i}]//div[@data-testid='headerDeclinedMessage']"):
                plan_name_el = self.get_web_elements(how='xpath', path=f"({xpath})[{i}]//h3")
                plan_name = plan_name_el[0].inner_text().strip() if plan_name_el else ''
                plan_cost = "Coverage Declined"
                review_details[plan_name] = plan_cost
                continue
            plan_name_el = self.get_web_elements(how='xpath', path=f"({xpath})[{i}]//h3")
            plan_cost_el = self.get_web_elements(how='xpath', path=f"({xpath})[{i}]//div[@class='cost']")
            plan_name = plan_name_el[0].inner_text().strip() if plan_name_el else ''
            plan_cost = plan_cost_el[0].inner_text().strip() if plan_cost_el else ''
            # Extract dollar amount
            match = re.search(r'\$([\d,]+\.\d+)', str(plan_cost))
            dollar_amount = match.group() if match else plan_cost
            review_details[plan_name] = dollar_amount
        return review_details



