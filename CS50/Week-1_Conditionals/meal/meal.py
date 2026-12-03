#Prompts the user for a time
def main():
    time = input("Enter a time: ").strip()
#Outputs whether it’s breakfast time, lunch time, or dinner time.
    output = convert(time)
    meal = False
    if 7 <= output <=8:
        meal = "breakfast time"
    elif 12 <= output <=13:
        meal = "lunch time"
    elif 18 <= output <=19:
        meal = "dinner time"
        
    if meal:
        print(meal)

def convert(time):
#Separate hour and minutes
    hour, minute = time.split(":")
    hour = int(hour)
#Convert to decimal
    minute = int(minute)/60

    return hour + minute

if __name__ == "__main__":
    main()
