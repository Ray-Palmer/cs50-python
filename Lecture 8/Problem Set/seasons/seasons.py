import re
import sys
import inflect
from datetime import date


def main():
    date_of_birth = input("Date of Birth: ")
    number_of_mins = get_minutes(date_of_birth)
    output = get_words_from_numbers(number_of_mins)
    print(output)


def isValidDate(bdate):
    if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", bdate):
        year, month, day = map(int, bdate.split('-'))
        return year, month, day


def get_minutes(dte):
    try:
        year, month, day = isValidDate(dte)
    except:
        sys.exit("Invalid date")

    current_date = date.today()
    diff_time = current_date - date(year, month, day)
    return diff_time.days * 24 * 60


def get_words_from_numbers(minutes):
    p = inflect.engine()
    output = p.number_to_words(minutes, andword='')
    return f"{output.capitalize()} minutes"


if __name__ == "__main__":
    main()
