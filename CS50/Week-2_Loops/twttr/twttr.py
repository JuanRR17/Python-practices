#Ask user for a string
text = input("Input: ")

def transform(txt):
    output = ""
    for i in txt:
        if i.lower() not in ("aeiou"):
            output += i
    return output

print("Input:", transform(text))
