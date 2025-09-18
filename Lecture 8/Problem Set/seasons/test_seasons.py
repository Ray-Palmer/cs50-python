from seasons import isValidDate


def main():
    test_validation()


def test_validation():
    assert isValidDate('1999-02-12') == (1999, 2, 12)
    assert isValidDate('1999-2-12') == None
    assert isValidDate("January 1, 2012") == None


if __name__ == '__main__':
    main()
