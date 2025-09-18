from plates import is_valid


def main():
    test_len()
    test_allnumer()
    test_zero()
    test_alpha()


def test_len():
    assert is_valid('AA') == True
    assert is_valid('AAAAAA') == True
    assert is_valid('AAAAAAAAA') == False


def test_allnumer():
    assert is_valid('PI3.14') == False


def test_zero():
    assert is_valid('BB0123') == False
    assert is_valid('HH1023') == True


def test_alpha():
    assert is_valid('12CCCC') == False
    assert is_valid('GG123G') == False
    assert is_valid("AA") == True
    assert is_valid("A2") == False
    assert is_valid("2A") == False
    assert is_valid("22") == False
    assert is_valid(" 2") == False


if __name__ == '__main__':
    main()
