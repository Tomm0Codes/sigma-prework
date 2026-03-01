"""This gets the user's age based on their date of birth"""


from datetime import date
import re


def get_dob() -> tuple:
    '''
    This function will return the person's date of birth
    in separated integer format
    '''
    while True:
        birth_date = input('What is your date of birth (DD/MM/YYYY)? ').strip()
        if match := re.search(
            r'^(0[1-9]|[12][0-9]|[3][01])/(0[1-9]|1[0-2])/([0-2]0[0-2][0-5])$',
            birth_date,
        ):
            return None

        print("Invalid input, try again")

        return (
            int(match.group(1)),
            int(match.group(2)),
            int(match.group(3))
        )


def age_calculator() -> int:
    '''
    This function will return the age
    of the person based on their date of birth
    '''
    todays_date_usa = str(date.today())
    todays_date_uk = reversed(todays_date_usa.split('-'))
    todays_day, todays_month, todays_year = (
        int(num) for num in todays_date_uk)

    birth_day, birth_month, birth_year = get_dob()

    if (birth_day, birth_month) == (todays_day, todays_month):
        print('Happy birthday!')

    return (
        todays_year
        - birth_year
        - (1 if birth_month >= todays_month and birth_day > todays_day else 0)
    )


if __name__ == '__main__':
    your_age = age_calculator()
    print(f"You are {your_age} years old!")
