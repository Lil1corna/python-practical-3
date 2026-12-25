from datetime import date


# Keys are student IDs; values store surname, name, patronymic and birth date.
# All ten records are fictional examples.
def create_students():
    return {
        "S01": ("Petrenko", "Olena", "Ivanivna", date(2008, 12, 25)),
        "S02": ("Kovalenko", "Maksym", "Oleh", date(2008, 2, 14)),
        "S03": ("Bondarenko", "Anna", "Petrivna", date(2007, 5, 6)),
        "S04": ("Shevchenko", "Andrii", "Mykolaiovych", date(2008, 9, 21)),
        "S05": ("Melnyk", "Sofia", "Serhiivna", date(2007, 12, 25)),
        "S06": ("Tkachenko", "Danylo", "Ihorovych", date(2008, 7, 12)),
        "S07": ("Kravchenko", "Maria", "Andriivna", date(2008, 3, 18)),
        "S08": ("Oliinyk", "Ivan", "Petrovych", date(2008, 11, 2)),
        "S09": ("Moroz", "Kateryna", "Olehivna", date(2007, 8, 30)),
        "S10": ("Savchenko", "Artem", "Ivanovych", date(2008, 4, 9))
    }


def print_record(key, record):
    surname, name, patronymic, birth = record
    print(f"{key}: {surname} {name} {patronymic}, {birth}")


def show_all(students):
    if not students:
        print("The dictionary is empty.")
    for key, record in students.items():
        print_record(key, record)


def add_student(students, key, surname, name, patronymic, birth):
    key = key.strip().upper()
    if not key or key in students:
        raise ValueError("The ID is empty or already exists.")
    if not all(part.strip() for part in (surname, name, patronymic)):
        raise ValueError("All name fields must be filled in.")
    if birth > date.today():
        raise ValueError("The birth date cannot be in the future.")
    students[key] = (surname.strip(), name.strip(), patronymic.strip(), birth)


def delete_student(students, key):
    del students[key.strip().upper()]


def show_sorted(students):
    if not students:
        print("The dictionary is empty.")
    for key in sorted(students):
        print_record(key, students[key])


def find_birthdays(students, today=None):
    if today is None:
        today = date.today()
    names = []
    for surname, name, patronymic, birth in students.values():
        if (birth.month, birth.day) == (today.month, today.day):
            names.append(f"{name} {surname}")
    return names


def show_birthdays(students):
    today = date.today()
    print(f"Birthdays today ({today}):")
    names = find_birthdays(students, today)
    if names:
        for name in names:
            print(name)
    else:
        print("No birthdays today.")


def read_student(students):
    key = input("Student ID: ")
    surname = input("Surname: ")
    name = input("First name: ")
    patronymic = input("Patronymic: ")
    birth = date.fromisoformat(input("Birth date (YYYY-MM-DD): "))
    add_student(students, key, surname, name, patronymic, birth)
    print("Student added.")


# Proposed team extensions:
# 6. Search students by month of birth.
# 7. Show the number of students born in each month.
def main(extra=None):
    students = create_students()
    extra = extra or {}
    while True:
        print("\n1. Show all  2. Add  3. Delete  4. Sort  5. Birthdays today")
        for key, (label, action) in extra.items():
            print(f"{key}. {label}")
        print("0. Exit")
        choice = input("Select: ").strip()
        try:
            if choice == "1":
                show_all(students)
            elif choice == "2":
                read_student(students)
            elif choice == "3":
                delete_student(students, input("Student ID: "))
                print("Student deleted.")
            elif choice == "4":
                show_sorted(students)
            elif choice == "5":
                show_birthdays(students)
            elif choice in extra:
                extra[choice][1](students)
            elif choice == "0":
                break
            else:
                print("Unknown menu option.")
        except ValueError as error:
            print("Invalid data:", error)
        except KeyError:
            print("Student ID not found.")


if __name__ == "__main__":
    main()
