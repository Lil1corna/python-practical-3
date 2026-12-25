from task1 import main


def students_by_month(students, month):
    if not 1 <= month <= 12:
        raise ValueError("Month must be from 1 to 12.")
    return {
        key: record for key, record in students.items()
        if record[3].month == month
    }


def month_counts(students):
    counts = {month: 0 for month in range(1, 13)}
    for record in students.values():
        counts[record[3].month] += 1
    return counts


def show_month(students):
    from task1 import show_sorted
    month = int(input("Month (1-12): "))
    print(f"Students born in month {month}:")
    show_sorted(students_by_month(students, month))


def show_month_counts(students):
    print("Number of birthdays by month:")
    for month, count in month_counts(students).items():
        print(f"{month:02d}: {count}")


if __name__ == "__main__":
    main({
        "6": ("Search by birth month", show_month),
        "7": ("Count birthdays by month", show_month_counts)
    })
