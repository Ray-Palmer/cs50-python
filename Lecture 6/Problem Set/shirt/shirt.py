import sys
from PIL import Image, ImageOps


def check_extension(file):
    if file.endswith(('.jpg', '.jpeg', '.png')):
        return True
    return False


# check errors
if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_file = sys.argv[1].lower()
output_file = sys.argv[2].lower()

if check_extension(input_file) == False:
    sys.exit("Invalid input")
if check_extension(output_file) == False:
    sys.exit("Invalid output")

if input_file[-4:] != output_file[-4:]:
    sys.exit("Input and output have different extensions")


# main program
try:
    imagefile = Image.open(input_file)
except FileNotFoundError:
   sys.exit("Input does not exist")

shirt = Image.open('shirt.png')
size = shirt.size
muppet = ImageOps.fit(imagefile, size)
muppet.paste(shirt, shirt)
muppet.save(output_file)
