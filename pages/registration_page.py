from selene import browser, have
import os

class RegistrationPage:
    def open(self):
        browser.open('https://demoqa.com/automation-practice-form')
        return self

    def fill_first_name(self, value):
        browser.element('#firstName').type(value)
        return self

    def fill_last_name(self, value):
        browser.element('#lastName').type(value)
        return self

    def fill_user_email(self, value):
        browser.element('#userEmail').type(value)
        return self

    def set_gender(self, value):
        browser.all('[name=gender]').element_by(have.value('Male')).element('..').click()
        return self

    def fill_user_number(self, value):
        browser.element('#userNumber').type(value)
        return self

    def set_dob(self, year, month, day):
        browser.element('#dateOfBirthInput').click()
        browser.all('.react-datepicker__year-select option').element_by(have.exact_text(year)).click()
        browser.all('.react-datepicker__month-select option').element_by(have.exact_text(month)).click()
        browser.element(f'.react-datepicker__day--0{day}').click()
        return self

    def set_subject(self, value):
        browser.element('#subjectsInput').type(value).press_enter()

    def set_hobbie(self, value):
        browser.all('.custom-checkbox').element_by(have.exact_text('Music')).click()
        return self

    def upload_picture(self, value):
        file_path = os.path.join(os.path.dirname(__file__), 'testfile.txt')
        browser.element('#uploadPicture').send_keys(file_path)
        return self

    def fill_current_address(self, value):
        browser.element('#currentAddress').type(value)
        return self

    def choose_state_and_city(self, state, city):
        browser.element('#state input').type(state).press_enter()
        browser.element('#city input').type(city).press_enter()
        return self

    def submint_form(self):
        browser.element('#submit').click()
        return self

    def should_have_registered_user(self,
                                    full_name,
                                    email,
                                    gender,
                                    number,
                                    dob,
                                    subject,
                                    hobbie,
                                    file_name,
                                    address,
                                    state_and_city):
        (browser.all('.table-responsive td:nth-child(2)')
        .should(have.exact_texts(
            full_name,
            email,
            gender,
            number,
            dob,
            subject,
            hobbie,
            file_name,
            address,
            state_and_city
        )))
        return self


