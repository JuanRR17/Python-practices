import validators

def main():
    print(validate(input("What's your email address? ")))

def validate(s:str) -> str:
    output = validators.email(s)
    if output:
        return "Valid"
    else:
        return "Invalid"

if __name__ == "__main__":
    main()