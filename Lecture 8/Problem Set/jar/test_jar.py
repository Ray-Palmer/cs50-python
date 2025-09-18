from jar import Jar


def main():
    test_init()
    test_str()
    test_deposit()
    test_withdraw()


def test_init():
    jar = Jar()
    assert jar.capacity == 12
    jar2 = Jar(22)
    assert jar2.capacity == 22


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar()
    jar.deposit(1)
    jar.size == 1
    jar.deposit(4)
    jar.size == 5


def test_withdraw():
    jar = Jar()
    jar.deposit(8)
    jar.withdraw(2)
    jar.size == 6
    jar.withdraw(6)
    jar.size == 0


if __name__ == '__main__':
    main()
