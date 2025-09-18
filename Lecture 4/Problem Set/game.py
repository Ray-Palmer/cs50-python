import random


def main():
    level = get_valid_level()
    secret_number = random.randint(1, level)
    play(secret_number, level)


def get_valid_level():
    while True:
        try:
            level = int(input("Level: "))
            if level <= 0:
                continue
            else:
                return level
        except ValueError:
            pass


def play(number, level):
    while True:
        try:
            guess = int(input("Guess: "))
            if guess < 0:
                continue
            else:
                if guess < number:
                    print("Too small!")
                elif guess > number:
                    print("Too large!")
                else:
                    print("Just right!")
                    break
        except ValueError:
            pass


if __name__ == '__main__':
    main()
