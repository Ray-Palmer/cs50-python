def main():
    res = get_percentage()

    if res <= 1:
        print('E')
    elif res >= 99:
        print('F')
    else:
        print(f"{res}%")


def get_percentage():
    while True:
        try:
            x, y = input("Fraction: ").split('/')
            result = (int(x) / int(y)) * 100
        except (ValueError, ZeroDivisionError):
            pass
        else:
            if result <= 100 and int(x) <= int(y):
                return round(result)


if __name__ == '__main__':
    main()
