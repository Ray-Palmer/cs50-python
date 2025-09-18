def main():
    sentence = input()
    print(convert(sentence))


def convert(emoji):
    new = emoji.replace(':)', '🙂')
    new = new.replace(':(', '🙁')
    return new


main()
