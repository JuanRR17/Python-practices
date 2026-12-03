def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    return s.isalnum() and start(s) and limits(s) and numbers(s)

def start(s):
    check = 0
    start = 2
    for i in s[:start]:
        if i.isalpha():
            check += 1
    return check == start

def limits(s):
    return 2 <= len(s) <= 6

def numbers(s):
    letters = ""
    numbers = ""
    for i in s:
        if i.isalpha():
            letters += i
        else:
            break
    numbers = s[len(letters):]
    if len(numbers) > 0:
        if numbers.isdigit():
            return numbers[0] != "0"
        else:
            return False
    else:
        return True

main()
