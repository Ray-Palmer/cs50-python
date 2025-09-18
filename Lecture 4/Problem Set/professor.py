from random import randint


def main():
    level = get_level()
    score = game(level)
    print(f"Score: {score}")


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level in [1, 2, 3]:
                return level
        except:
            pass


def generate_integer(level):
    if level == 1:
        x = randint(0, 9)
        y = randint(0, 9)
    elif level == 2:
        x = randint(10, 99)
        y = randint(10, 99)
    else:
        x = randint(100, 999)
        y = randint(100, 999)

    return x, y


def game(level):
    score = 0
    count = 0

    while count != 10:
        x, y = generate_integer(level)
        tries = 3

        while True:
            try:
                if tries != 0:
                    print(f"{x} + {y} = ", end='')
                    inp = int(input())
                    if inp != (x + y):
                        tries -= 1
                        raise ValueError
                    else:
                        score += 1
                else:
                    print(f"{x} + {y} = {x + y}")
                    break
            except ValueError:
                print('EEE')
            else:
                break

        count += 1

    return score


if __name__ == "__main__":
    main()
