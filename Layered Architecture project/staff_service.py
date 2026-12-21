
from data_access.repositories import add_employee, view_employees, update_employee, update_availability, delete_employee


STAFF_ROLES = ["cabin crew", "ground staff", "maintenance staff"]


def read_id():
    employee_id = int(input("enter staff id: "))
    return employee_id


def read_name(prompt):
    name = input(prompt).strip()
    while name == "":
        print("name cannot be empty")
        name = input(prompt).strip()
    return name


def staff_rows():
    data = view_employees()
    staff = []

    for row in data:
        if row[2] in STAFF_ROLES:
            staff.append(row)

    return staff


def find_staff(employee_id):
    data = staff_rows()

    for staff in data:
        if staff[0] == employee_id:
            return staff

    return None


def print_staff(data):
    if len(data) == 0:
        print("no staff found")
    else:
        print("\nid | name | role | phone | availability")
        print("-" * 60)

        for staff in data:
            print(f"{staff[0]} | {staff[1]} | {staff[2]} | {staff[3] or '-'} | {str(staff[4]).upper()}")


def add_staff(role):
    if role not in STAFF_ROLES:
        print("invalid staff role")
        return

    name = read_name("enter staff name: ")
    phone = input("enter phone number: ")

    add_employee(name, role, phone)
    print("staff added successfully")


def view_staff(role=None):
    if role is not None and role not in STAFF_ROLES:
        print("invalid staff role")
        return

    if role is None:
        data = staff_rows()
    else:
        data = view_employees(role)

    print_staff(data)


def update_staff():
    employee_id = read_id()

    if find_staff(employee_id) is None:
        print("staff not found")
        return

    name = read_name("enter new staff name: ")
    phone = input("enter new phone number: ")

    result = update_employee(employee_id, name, phone)

    if result > 0:
        print("staff updated successfully")
    else:
        print("staff not found")


def delete_staff():
    employee_id = read_id()

    if find_staff(employee_id) is None:
        print("staff not found")
        return

    result = delete_employee(employee_id)

    if result > 0:
        print("staff deleted successfully")
    else:
        print("staff not found")


def change_availability():
    employee_id = read_id()

    if find_staff(employee_id) is None:
        print("staff not found")
        return

    availability = input("enter availability (AVAILABLE/UNAVAILABLE): ").upper()

    if availability == "AVAILABLE" or availability == "UNAVAILABLE":
        result = update_availability(employee_id, availability)

        if result > 0:
            print("availability updated successfully")
        else:
            print("staff not found")
    else:
        print("enter AVAILABLE or UNAVAILABLE")


def available_staff():
    data = staff_rows()
    available = []

    for staff in data:
        if str(staff[4]).upper() == "AVAILABLE":
            available.append(staff)

    print_staff(available)
