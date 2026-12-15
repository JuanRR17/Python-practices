import sys
import os

from PIL import Image

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
if len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

extension1 = os.path.splitext(sys.argv[1])[1].lower()
extension2 = os.path.splitext(sys.argv[2])[1].lower()

valid_extensions = {"jpg","jpeg","png"}

if extension1 not in valid_extensions or extension2 not in valid_extensions:
    sys.exit("Invalid input")    

if extension1 != extension2:
    sys.exit("Input and output have different extensions")

try:
    shirt = Image.open("shirt.png")
    size = shirt.size

    photo = Image
    
except FileNotFoundError:
    sys.exit("Input does not exist")
