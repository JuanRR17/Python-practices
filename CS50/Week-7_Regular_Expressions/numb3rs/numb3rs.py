import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip:str):
    count = 0
    subpattern = r"(0|1?\d{1,2}|2[0-4]\d|25[0-5])"
    pattern = rf"^({subpattern}\.){{3}}{subpattern}$"
    #pattern = r"^((0|1?\d{1,2}|2[0-4]\d|25[0-5])\.){3}(0|1?\d{1,2}|2[0-4]\d|25[0-5])$"

    if match := re.search(pattern,ip):
        values = match.group().split(".")
        for value in values:
            value = int(value)
            if 0 <= value <= 255:
                count += 1

    return count == 4

if __name__ == "__main__":
    main()