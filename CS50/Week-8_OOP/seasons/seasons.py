from datetime import date
import re
import sys
import inflect

class BirthDate:
    def __init__(self, birthdate:date) -> None:
        self.birthdate = birthdate
        self.p = inflect.engine()

    def minutes_since_birth(self) -> int:
        today = date.today()
        
        if self.birthdate > today:
            raise ValueError("Birth date cannot be in the future")
    
        difference = today - self.birthdate
        return round(difference.total_seconds() / 60)

    def minutes_in_words(self) -> str:
        
        return f"{self.p.number_to_words(self.minutes_since_birth(), andword='').capitalize()} minutes"

def main():
    try:
        birthdate = calculate(input("Date of Birth: "))
        person = BirthDate(birthdate)
        print(person.minutes_in_words())
    except ValueError as error:
        print(error)
        sys.exit(1)

def calculate(s:str) -> date:
    pattern = r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})"

    match = re.fullmatch(pattern,s)

    if not match:
        raise ValueError("Invalid date")
    
    year = int(match.group("year"))
    month = int(match.group("month"))
    day = int(match.group("day"))

    return date(year, month, day)
    
if __name__ == "__main__":
    main()