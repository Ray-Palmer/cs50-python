import pytest
from working import convert


def main():
    test_time()
    test_minute_and_hour()
    test_break()


def test_time():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("10 PM to 8 AM") == "22:00 to 08:00"


def test_minute_and_hour():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("10:30 PM to 8:50 AM") == "22:30 to 08:50"


def test_break():
    with pytest.raises(ValueError):
        convert("17:67 AM to 81:99 PM")
    with pytest.raises(ValueError):
        convert("cat AM to dog PM")
    with pytest.raises(ValueError):
        convert("2 AM - 7 PM")
    with pytest.raises(ValueError):
        convert("9:12 AM : 9:48 PM")


if __name__ == '__main__':
    main()
