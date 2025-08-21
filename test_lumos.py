import pytest
from tests.base_test import BaseTest
from pages.enrollment_lumos.enrollment_lumos_benefits_plans_page import EnrollmentLumosBenefitsPlansPage
from pages.enrollment_lumos.enrollment_lumos_base_page import EnrollmentLumosBasePage
from faker import Faker
import test_data.api_employee as api_employee

class TestLumos(BaseTest):
    def test_lumos_nh_flow_employee_login_plan36626(self, page):
        fake = Faker()
        organization_36626 = 'QA Automation - CICD - New Hire Lumos'
        assert_array = []
        enrollment_lumos_benefits_page = EnrollmentLumosBenefitsPlansPage(page)
        enrollment_lumos_base_page = EnrollmentLumosBasePage(page)

        employee_36626 = api_employee.create_api_employee(organization_36626)
        enrollment_lumos_base_page.login_employee(employee_36626)
        enrollment_lumos_benefits_page.check_terms_of_use_for_software_application()
        enrollment_lumos_benefits_page.get_started_on_new_home_page()
        enrollment_lumos_benefits_page.before_you_get_started_button()
        enrollment_lumos_benefits_page.lets_continue_button_on_different_pages(my_profile_upload=True)
        enrollment_lumos_benefits_page.lets_continue_button_on_different_pages(my_profile=True)

        survey_details = [
            {
                "question": "This is a Multiple Choice Question type Survey( Tobacco Type)",
                "type": "radio-button",
                "answer": "Yes"
            },
            {
                "question": "This is a Multiple Choice Question type Survey( Tobacco Spouse)",
                "type": "radio-button",
                "answer": "Yes"
            },
            {
                "question": "This is a Multiple Select Question type",
                "type": "checkbox",
                "answer": ["No", "Certainly Not"]
            },
            {
                "question": "This is a Text Question Type. Please provide Input",
                "type": "text",
                "answer": "This is a text answer"
            }
        ]

        family_details = [
            {"first_name": fake.first_name(), "last_name": fake.last_name(), 'ssn': fake.ssn()},
            {"first_name": fake.first_name(), "last_name": fake.last_name(), 'ssn': fake.ssn()}
        ]
        benefits = {
            'Health': [
                {
                    "Medical": "Prime PPO (BlueOption 3359)",
                },
                {
                    "Vision": "Plan 1 Enhanced Plan",
                },
                {
                    "Dental": "Delta Dental PPO",
                }
            ],
            'Employer-Paid': [
                {
                    "Basic Employee Life": "Basic Employee Life",
                },
                {
                    "Basic Spouse Life": "Basic Spouse Life",
                },
                {
                    'Basic Long Term Disability': 'Decline',
                }
            ],
            'Life and Disability': [
                {
                    'Voluntary Employee Life': 'Voluntary Employee Life',
                    'volume': '$160000.00'
                },
                {
                    'Voluntary Spouse Life': 'Voluntary Spouse Life',
                    'volume': '$50000.00'
                },
                {
                    'Voluntary Short Term Disability': 'Voluntary Short Term Disability',
                }
            ],
            'Other Benefits': [
                {
                    'Critical Illness Employee': 'Critical Illness EE',
                },
                {
                    'Critical Illness 2': 'Critical Illness Family',
                }
            ]
        }

        enrollment_lumos_benefits_page.add_family_member_flow(relationship_list=['Spouse', 'Child'], family_details=family_details)
        enrollment_lumos_benefits_page.answer_survey_questions(survey_details)
        enrollment_lumos_benefits_page.enroll_into_benefits(benefits)
        enrollment_lumos_benefits_page.lets_continue_button_on_different_pages(benefits=True)
        enrollment_lumos_benefits_page.lets_continue_button_on_different_pages(benefit_details=True)
        review_page_data = enrollment_lumos_benefits_page.validate_review_and_checkout_page(health=True,
                                                                                            employer_paid=True,
                                                                                            life_and_disability=True,
                                                                                            other_benefits=True)
        expected_data = {
            'Health': {
                'Prime PPO (BlueOption 3359)': '$1,214.35',
                'Plan 1 Enhanced Plan': '$24.82',
                'Delta Dental PPO': '$66.42'
            },
            'Employer-Paid': {
                'Basic Employee Life': '$1.20',
                'Basic Spouse Life': '$1.20',
                'Basic Long Term Disability': 'Coverage Declined'
            },
            'Life and Disability': {
                'Voluntary Employee Life': '$19.20',
                'Voluntary Spouse Life': '$6.00',
                'Voluntary Short Term Disability': '$0.46'
            },
            'Other Benefits': {
                'Critical Illness EE': '$84.00',
                'Critical Illness Family': '$1.20'
            }
        }
        enrollment_lumos_benefits_page.checkout()
        if review_page_data != expected_data:
            assert_array.append("Review Page Data is not matching with the expected data.")
        assert not assert_array, assert_array

