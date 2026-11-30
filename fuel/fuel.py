"""
implement a program that prompts the user for a fraction, formatted as X/Y,
wherein X is a non-negative integer and Y is a positive integer,
and then outputs, as a percentage rounded to the nearest integer, how much fuel is in the tank.
If, though, 1% or less remains, output E instead to indicate that the tank is essentially empty.
And if 99% or more remains, output F instead to indicate that the tank is essentially full.

If, though, X or Y is not an integer, X is greater than Y, or Y is 0, instead prompt the user again.
(It is not necessary for Y to be 4.) Be sure to catch any exceptions like ValueError or ZeroDivisionError.
"""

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
