import dataclasses
from typing import Tuple

@dataclasses.dataclass
class User:
    first_name: str
    last_name: str
    email: str
    gender: str
    number: str
    dob: Tuple[str, str, str]
    subject: str
    hobbies: str
    picture: str
    current_address: str
    location: Tuple[str, str]

    @property
    def full_name(self) -> str:
       return f'{self.first_name} {self.last_name}'

    @property
    def date_of_birth(self) -> str:
        year, month, day = self.dob
        return f'{int(day):02d} {month},{year}'

    @property
    def user_subjects(self) -> str:
        return f'{self.subject}'

    @property
    def state_and_city(self) -> str:
        state, city = self.location
        return f'{state} {city}'