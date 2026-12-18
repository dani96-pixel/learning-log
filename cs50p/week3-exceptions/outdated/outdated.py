# outdated.py

"""
In a file called outdated.py, implement a program that
prompts the user for a date, anno Domini, in
month-day-year order, formatted like 9/8/1636 or
September 8, 1636.

Then output that same date in YYYY-MM-DD format.
If the user's input is not a valid date in either
format, prompt the user again.
"""

MONTHS: dict[str, int] = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12,
}


def validate_date(month: int, day: int, year: int) -> bool:
    if month < 1 or month > 12:
        return False
    if day < 1 or day > 31:
        return False
    if year < 1:
        return False
    return True


def format_date(month: int, day: int, year: int) -> str:
    return f"{year:04}-{month:02}-{day:02}"


def main() -> None:
    while True:
        try:
            user_input = input("Date: ").strip()

            if user_input.count("/") == 2:
                parts = user_input.split("/")
                month = int(parts[0])
                day = int(parts[1])
                year = int(parts[2])

            elif "," in user_input:
                parts = user_input.split()
                if len(parts) != 3 or not parts[1].endswith(","):
                    raise ValueError

                month_name = parts[0].title()
                month = MONTHS[month_name]
                day = int(parts[1][:-1])
                year = int(parts[2])

            else:
                raise ValueError

            if validate_date(month, day, year):
                print(format_date(month, day, year))
                break
            print("Invalid date")

        except (ValueError, KeyError):
            print("Invalid date")


if __name__ == "__main__":
    main()
