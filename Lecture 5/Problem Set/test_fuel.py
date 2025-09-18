import pytest
from fuel import gauge, convert


def main():
    test_arguments()


def test_arguments():
    assert convert('1/2') == 50
    assert gauge(25) == '25%'
    assert convert('1/100') == 1
    assert gauge(1) == 'E'
    assert convert('99/100') == 99
    assert gauge(99) == 'F'


def test_zerodivision():
    with pytest.raises(ZeroDivisionError):
        convert('2/0')


def test_velueerror():
    with pytest.raises(ValueError):
        convert('bird/plane')


if __name__ == '__main__':
    main()
