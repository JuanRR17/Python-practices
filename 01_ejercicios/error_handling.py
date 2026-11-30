# Nested exception handling
try:
    value = input("Enter a number between 1 and 10: ")
    try:
        number = int(value)
        if 1 <= number <= 10:
            print("Thanks, that is a valid number.")
        else:
            raise ValueError("Number out of range.")
    except ValueError as inner_error:
        print(f"Invalid input: {inner_error}")
except Exception as outer_error:
    print(f"Unexpected error: {outer_error}")