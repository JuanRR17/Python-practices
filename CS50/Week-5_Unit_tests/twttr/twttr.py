#Ask user for a string
def main():
        text = input("Input: ").strip()
        shorten(text)
        print("Output:", shorten(text))

def shorten(word):
    output = ""
    for i in word:
        if i.lower() not in ("aeiou"):
            output += i
    return output.strip()

if __name__ == "__main__":
    main()