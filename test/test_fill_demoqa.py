from pages.registration_page import RegistrationPage

def test_fill_demoqa():
    registration_page = RegistrationPage()
    registration_page.open()

    registration_page.fill_first_name("Иван")
    registration_page.fill_last_name("Иванов")
    registration_page.fill_user_email("ivaniv@gmail.com")
    registration_page.set_gender("Male")
    registration_page.fill_user_number("1949949949")
    registration_page.set_dob('1990', 'January', '01')
    registration_page.set_subject('English')
    registration_page.set_hobbie("Music")
    registration_page.upload_picture('testfile.txt')
    registration_page.fill_current_address("Пушкинская 23")
    registration_page.choose_state_and_city('Rajasthan', 'Jaiselmer')
    registration_page.submint_form()
    registration_page.should_have_registered_user(
        'Иван Иванов',
        'ivaniv@gmail.com',
        'Male',
        '1949949949',
        '01 January,1990',
        'English',
        'Music',
        'testfile.txt',
        'Пушкинская 23',
        'Rajasthan Jaiselmer'
    )
    print("Тест пройден")

