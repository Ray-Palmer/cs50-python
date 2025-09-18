from bank import value


def main():
    test_zero()


def test_zero():
    assert value('hello') == 0
    assert value('Hello') == 0
    assert value("Hello how are you") == 0


def test_twenty():
    assert value('Hi') == 20
    assert value('Hey') == 20
    assert value("how are you") == 20


def test_hundreed():
    assert value("What's up?") == 100
    assert value('morning') == 100


if __name__ == '__main__':
    main()
