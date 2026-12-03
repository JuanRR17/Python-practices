def main():
    while True:
        try:
            fraction = input("Fraction: ")
            divider_index = fraction.index("/")
            x = int(fraction[:divider_index])
            y = int(fraction[divider_index+1:])

        except ValueError:
            print("Enter a valid format.")
            continue

        if y <= 0:
            print("Y must be a positive integer")
            continue
        if x < 0:
            print("X must be non-negative integer.")
            continue
        if x > y:
            print("X must be smaller than Y")
            continue

        percentage = (x/y)*100

        if percentage <= 1:
            print("E")
        elif percentage >= 99:
            print("F")
        else:
            print(f"{round(percentage)}%", end="")
        break

main()
