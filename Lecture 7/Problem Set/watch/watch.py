import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    if mathces := re.search(r'"https?://(?:www\.)?youtube\.com/embed/([a-zA-Z0-9]+)"', s):
        return f"https://youtu.be/{mathces.group(1)}"


if __name__ == "__main__":
    main()
