def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    #Remove $ symbol
    no_dollar = float(d.split("$")[1])

    return no_dollar

def percent_to_float(p):
    #Remove % symbol
    no_percentage = float(p.split("%")[0])/100

    return no_percentage

main()

