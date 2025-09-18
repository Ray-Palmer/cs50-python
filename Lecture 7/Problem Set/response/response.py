from validator_collection import validators


def main():
    email_from_user = input("What's your email address? ")
    try:
        isValid = validators.email(email_from_user)
        print("Valid")
    except ValueError:
        print("Invalid")


if __name__ == "__main__":
    main()
