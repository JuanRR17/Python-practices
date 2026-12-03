from pyfiglet import Figlet
import sys
import random

try:
    check = sys.argv
    if len(check) == 2 or len(check) > 3:
        raise ValueError
    figlet = Figlet()
    fonts_list = figlet.getFonts()
    if len(check) == 1:
        font = random.choice(fonts_list)
    elif sys.argv[1] not in ["-f", "--font"]:
        raise ValueError
    elif sys.argv[2] not in fonts_list:
        raise ValueError
    if len(check) == 3:
        font = sys.argv[2]
except ValueError:
    sys.exit("Invalid usage")
else:
    user_input = input("Input: ")
    figlet.setFont(font=font)
    print(figlet.renderText(user_input))
