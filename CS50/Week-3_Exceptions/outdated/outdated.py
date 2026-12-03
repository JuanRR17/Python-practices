months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def main():
    while True:
        try:
            date = input("Date: ")
            # Check if input is in format with /
            if len(date.split("/")) == 3:
                date_parts = date.split("/")
                month = int(date_parts[0])
                if not (1 <= month <= 12):
                    raise ValueError
                day = int(date_parts[1])

            #Check if input is in format with spaces
            elif len(date.split(" ")) == 3:
                date_parts = date.split(" ")
                month = date_parts[0]
                # Check month it's in the months list
                if not isinstance(month, str):
                    raise TypeError
                if not month in months:
                    raise ValueError
                month = months.index(month) + 1
                # Validate day
                day = date_parts[1]
                if "," not in day:
                    raise ValueError
                else:
                    coma = day.index(",")
                    day = int(day[:coma])
            else:
                raise ValueError("Invalid format")

            # Validate year
            year = int(date_parts[2])
            if not isinstance(year, int):
                raise ValueError
            if not (0 < year < 2026):
                raise ValueError

            if not isinstance(day, int):
                raise ValueError
            if not (1 <= day <= 31):
                raise ValueError


        except (ValueError, IndentationError, TypeError) as e:
            print(f"Error: {e}")
            continue
        except EOFError:
            print(end="\n")
            break
        else:
            print(f"{year}-{month:02d}-{day:02d}", end="")
            break

main()
