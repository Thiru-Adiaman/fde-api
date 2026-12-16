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
    "December",
]


def main():
    while True:
        date_str = input("Date: ").strip()

        # Case 1: MM/DD/YYYY format
        if "/" in date_str:
            parts = date_str.split("/")
            if len(parts) != 3:
                continue

            try:
                month = int(parts[0])
                day = int(parts[1])
                year = int(parts[2])
            except ValueError:
                continue

            if 1 <= month <= 12 and 1 <= day <= 31 and year > 0:
                print(f"{year:04}-{month:02}-{day:02}")
                break

        # Case 2: Month DD, YYYY format
        elif "," in date_str:
            parts = date_str.split(",")
            if len(parts) != 2:
                continue

            month_day_parts = parts[0].strip().split()
            if len(month_day_parts) != 2:
                continue

            month_name, day_str = month_day_parts
            year_str = parts[1].strip()

            if month_name not in months:
                continue

            try:
                month = months.index(month_name) + 1
                day = int(day_str)
                year = int(year_str)
            except ValueError:
                continue

            if 1 <= month <= 12 and 1 <= day <= 31 and year > 0:
                print(f"{year:04}-{month:02}-{day:02}")
                break


if __name__ == "__main__":
    main()