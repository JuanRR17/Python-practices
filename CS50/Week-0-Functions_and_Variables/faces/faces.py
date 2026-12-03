#Function "convert" that accepts a str as input and returns that same input with :) converted to corresponding emoticon
#All other text should be returned unchanged.
def convert(text):
       return text.replace(":)","🙂").replace(":(","🙁")

#Function "main" that prompts the user for input, calls convert on that input, and prints the result.
def main():
    text = convert(input())
    print(text, end="")

#Call function "main"
main()
