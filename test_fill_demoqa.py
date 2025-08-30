from pages.registration_page import RegistrationPage
from users import User

def test_form_submission():
    registration_page = RegistrationPage()
    ivan = User(first_name='Иван',
                 last_name='Иванов',
                 email='ivaniv@gmail.com',
                 gender="Male",
                 number='1949949949',
                 dob=('1990', 'January', '01'),
                 subject='English',
                 hobbies='Music',
                 picture='testfile.txt',
                 current_address='Пушкинская 23',
                 location=('Rajasthan', 'Jaiselmer')
                 )

    registration_page.open()
    registration_page.register(ivan)
    registration_page.should_have_registered(ivan)
    print('Тест пройден')