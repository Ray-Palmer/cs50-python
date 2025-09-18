from numb3rs import validate


def main():
    test_words()
    test_numbers()


def test_words():
    assert validate("hello how is your day going?") == False
    assert validate("!@#$%!@>#?>$3.!@$#") == False
    assert validate("i.you.we.they.") == False


def test_numbers():
    assert validate("1.2.3.4") == True
    assert validate("255.255.255.255") == True
    assert validate("10000.1.1.1") == False
    assert validate("255.256.255.255") == False
    assert validate("1.234.900.8") == False
    assert validate("1.1.1.500") == False


if __name__ == '__main__':
    main()
