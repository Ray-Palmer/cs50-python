import sys
import random

from pyfiglet import Figlet

figlet = Figlet()
figlet.getFonts()

if len(sys.argv) == 1:
    isRandom = True
elif len(sys.argv) == 3 and sys.argv[1] == '-f' or sys.argv[1] == '--font':
    isRandom = False
else:
    sys.exit("Invalid usage")

if isRandom == False:
    try:
        figlet.setFont(font=sys.argv[2])
    except:
        sys.exit("Invalid usage")
else:
    font = random.choice(figlet.getFonts())

prompt = input("Input: ")

print("Output:")
print(figlet.renderText(prompt))
