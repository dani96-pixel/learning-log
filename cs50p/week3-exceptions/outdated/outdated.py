
#outdated.py

"""
In a file called outdated.py, implement a program that
prompts the user for a date, anno Domini, in
month-day-year order, formatted like 9/8/1636 or
September 8, 1636.

Then output that same date in YYYY-MM-DD format.
If the user's input is not a valid date in either
format, prompt the user again.
"""

months = {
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
    "December": 12
}


def validate_date(month, day, year):
    if month < 1 or month > 12:
        return False

    if day < 1 or day > 31:
        return False

    if year < 1:
        return False

    return True


def format_date(month, day, year):
    return f"{year:04}-{month:02}-{day:02}"


def main():
    while True:
        try:
            prompt = input("Date: ").strip().title()

            if prompt.count("/") == 2:
                date = prompt.split("/")

                month = int(date[0])
                day = int(date[1])
                year = int(date[2])

            elif prompt.count(",") == 1:
                date = prompt.split()

                if len(date) != 3:
                    raise ValueError

                month = months[date[0]]
                day = int(date[1].replace(",", ""))
                year = int(date[2])

            else:
                raise ValueError

            if validate_date(month, day, year):
                print(format_date(month, day, year))
                break

        except (ValueError, KeyError, IndexError):
            pass


if __name__ == "__main__":
    main()

