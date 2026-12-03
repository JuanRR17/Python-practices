grocery_list = {}  # {BANANA: 2, APPLE: 1}

while True:
    try:
        item = input("").upper()
        grocery_list[item] += 1
    except KeyError:
        grocery_list[item] = 1
    except EOFError:
        break

for item in sorted(grocery_list):
    print(f"{grocery_list[item]} {item}")

