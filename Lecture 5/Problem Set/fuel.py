def main():
    fraction = input("Fraction: ")
    converted_value = convert(fraction)
    print(gauge(converted_value))


def convert(fraction):
    while True:
        try:
            x, y = fraction.split('/')
            result = (int(x) / int(y)) * 100

            if result <= 100 and int(x) <= int(y):
                return round(result)
            else:
                fraction = input("Fraction: ")
        except (ValueError, ZeroDivisionError):
            raise


def gauge(percentage):
    if percentage <= 1:
        return 'E'
    elif percentage >= 99:
        return 'F'
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
