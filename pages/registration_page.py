from selene import browser, have, by
import os
from users import User

class RegistrationPage:
    def __init__(self):
        self.first_name = browser.element('[id="firstName"]')
        self.last_name = browser.element('[id="lastName"]')
        self.user_email = browser.element('[id="userEmail"]')
        self.user_gender = browser.element('#genterWrapper')
        self.user_phone_nuber = browser.element('[id="userNumber"]')
        self.year_of_birth = browser.all('.react-datepicker__year-select option')
        self.month_of_birth = browser.all('.react-datepicker__month-select option')
        self.date_of_birth = browser.element('[id = "dateOfBirthInput"]')
        self.day_of_birth = browser.all('.react-datepicker__day:not(.react-datepicker__day--outside-month)')
        self.subject_enter = browser.element('[id="subjectsInput"]')
        self.subject_type = browser.element('#subjectsInput')
        self.subject_click = browser.all('.subjects-auto-complete__menu div')
        self.user_hobby = browser.element('#hobbiesWrapper')
        self.user_picture = browser.element('[id="uploadPicture"]')
        self.user_address = browser.element('[id="currentAddress"]')
        self.user_state = browser.element('#state input')
        self.user_city = browser.element('#city input')
        self.submit_button = browser.element('[id="submit"]')
        self.result_table = browser.all('tbody tr td:nth-child(2)')

    def open(self):
        browser.open('https://demoqa.com/automation-practice-form')
        browser.execute_script('window.scrollBy(0, 500)')
        return self

    def set_dob(self, year, month, day):
        self.date_of_birth.click()
        self.year_of_birth.element_by(have.exact_text(year)).click()
        self.month_of_birth.element_by(have.exact_text(month)).click()
        self.day_of_birth.element_by(have.exact_text(str(int(day)))).click()
        return self

    def set_subject(self, type_letter, value):
        self.subject_type.type(type_letter)
        self.subject_click.element_by(have.exact_text(value)).click()
        return self

    def choose_location(self, state, city):
        self.user_state.type(state).press_enter()
        self.user_city.type(city).press_enter()
        return self

    def should_have_registered(self,user: User):
        self.result_table.should(have.exact_texts(
            user.full_name,
            user.email,
            user.gender,
            user.number,
            user.date_of_birth,
            user.user_subjects,
            user.hobbies,
            user.picture,
            user.current_address,
            user.state_and_city
        ))
        return self

    def register(self, user: User):
        self.first_name.type(user.first_name)
        self.last_name.type(user.last_name)
        self.user_email.type(user.email)
        self.user_gender.element(by.text(user.gender)).click()
        self.user_phone_nuber.type(user.number)
        self.set_dob(*user.dob)
        self.subject_enter.type(user.subject).press_enter()
        self.user_hobby.element(by.text(user.hobbies)).click()
        self.user_picture.send_keys(os.path.join(os.path.dirname(__file__), 'testfile.txt'))
        self.user_address.set_value(user.current_address)
        self.choose_location(*user.location)
        self.submit_button.click()