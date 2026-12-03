import inflect

p = inflect.engine()
names_list = []

while True:
    try:
        name = input("Name: ")
        names_list.append(name)
    except EOFError:
        names_output = p.join(names_list)
        print(f"\nAdieu, adieu, to {names_output}")
        break
