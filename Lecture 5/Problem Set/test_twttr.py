from twttr import shorten


def main():
    test_lowercase()
    test_uppercase()
    test_numbers()


def test_lowercase():
    assert shorten('hello') == 'hll'
    assert shorten("how are you doing today?") == "hw r y dng tdy?"
    assert shorten('twitter') == 'twttr'


def test_uppercase():
    assert shorten("HELLO, WORLD") == "HLL, WRLD"
    assert shorten("WHAT A WONDERFUL DAY TODAY!") == "WHT  WNDRFL DY TDY!"
    assert shorten('TWITTER') == 'TWTTR'


def test_numbers():
    assert shorten('1234567890') == '1234567890'


def test_punctuation():
    assert shorten(',.?!') == ',.?!'


if __name__ == '__main__':
    main()
