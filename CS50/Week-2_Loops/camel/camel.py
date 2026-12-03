def main():
    name = input("camelCase: ")
    snake_name = snake(name)
    print("snake_case:",snake_name)

def snake(name):
    name = name.strip()
    output = []
    for i in range(len(name)):
        if name[i].isupper():
            output.append("_")
            output.append(name[i].lower())
        else:
            output.append(name[i])

    return "".join(output)

main()




