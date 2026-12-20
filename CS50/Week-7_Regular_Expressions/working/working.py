import re
import sys


def main():
    print(convert(input("Hours: ")))

# 9:00 AM to 5:00 PM
# 9 AM to 5 PM
# 9:00 AM to 5 PM
# 9 AM to 5:00 PM

def convert(s):
    hour1 = r"(?P<hour1>[1-9]|1[0-2])(?P<minutes1>:[0-5]\d)?"
    hour2 = r"(?P<hour2>[1-9]|1[0-2])(?P<minutes2>:[0-5]\d)?"
    am_pm1 = r"(?P<am_pm1>AM|PM)"
    am_pm2 = r"(?P<am_pm2>AM|PM)"
    pattern = rf"^{hour1} {am_pm1} to {hour2} {am_pm2}$"
    if match := re.search(pattern,s):
        hour1 = int(match.group("hour1"))
        if min1 := match.group("minutes1"):
            min1 = int(min1[1:])
        else:
            min1 = "00"
        ampm1 = match.group("am_pm1")

        hour2 = int(match.group("hour2"))
        if min2 := match.group("minutes2"):
            min2 = int(min2[1:])
        else:
            min2 = "00"

        ampm2 = match.group("am_pm2")

        if ampm1 == "PM":
            if hour1 < 12:
                hour1 += 12
        elif hour1 == 12:
            hour1 = "00"
        if ampm2 == "PM":
            if hour2 < 12:
                hour2 += 12
        elif hour2 == 12:
            hour2 = "00"
        
        output = f"{hour1:02}:{min1:02} to {hour2:02}:{min2:02}"
        return output
    else:
        raise ValueError

...


if __name__ == "__main__":
    main()