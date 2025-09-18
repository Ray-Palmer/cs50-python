def main():
    text = input("Input: ")
    print("Output: " + shorten(text))


def shorten(word):
    res = ''
    for letter in word:
        if letter.lower() not in ['a', 'e', 'i', 'o', 'u']:
            res += letter

    return res


if __name__ == "__main__":
    main()
