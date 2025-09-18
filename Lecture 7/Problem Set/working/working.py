import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    text = re.search(r"^([0-9][0-2]*):?([0-5][0-9])* ((?:A|P)M) to ([0-9][0-2]*):?([0-5][0-9])* ((?:A|P)M)$", s)
    if text:
        lst = text.groups()
        if int(lst[0]) > 12 or int(lst[3]) > 12:
            raise ValueError
        first_part = get_time(lst[0], lst[1], lst[2])
        second_part = get_time(lst[3], lst[4], lst[5])
        return f"{first_part} to {second_part}"
    else:
        raise ValueError


def get_time(hour, minute, apm):
    if apm == 'PM':
        if int(hour) == 12:
            hour_for_return = 12
        else:
            hour_for_return = int(hour) + 12
    else:
        if int(hour) == 12:
            hour_for_return = 0
        else:
            hour_for_return = int(hour)

    if minute == None:
        minute_for_return = '00'
    else:
        minute_for_return = minute

    return f"{hour_for_return:02}:{minute_for_return}"


if __name__ == "__main__":
    main()
