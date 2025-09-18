import pytest
from um import count


def main():
    test_capital_letter()
    test_sentences()
    test_break()


def test_capital_letter():
    assert count("Um?") == 1
    assert count("Um.") == 1
    assert count("Um!") == 1


def test_sentences():
    assert count("um, hello, um, world") == 2
    assert count("Um, thanks for the album.") == 1
    assert count("Um, hello, um, how, um, are you?") == 3


def test_break():
    assert count("yummy") == 0
    assert count("instrumentality") == 0
    assert count("circumference") == 0
    assert count("consumption") == 0


if __name__ == '__main__':
    main()
