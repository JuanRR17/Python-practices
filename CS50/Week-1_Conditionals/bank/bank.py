#Prompts the user for a greeting.
greeting = input("Greetings!")

#Ignore any leading whitespace in the user’s greeting, and treat the user’s greeting case-insensitively.
greeting = greeting.strip().lower()

# If the greeting starts with “hello”, output $0.
if greeting.startswith("hello"):
    output = 0

# If the greeting starts with an “h” (but not “hello”), output $20.
elif greeting.startswith("h"):
    output = 20

# Otherwise, output $100.
else:
    output = 100

print(f"${output}")
