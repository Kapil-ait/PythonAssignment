from data_access.repositories import add_employee, view_employees, update_employee, delete_employee

def add_pilot():
    name = input("enter pilot name: ")
    phone = input("enter phone number: ")
    license_no = input("enter license number: ")
    license_expiry = input("enter license expiry date (yyyy-mm-dd): ")
    add_employee(name, "pilot", phone, license_no, license_expiry)
    print("pilot added successfully")


def view_pilots():
    data = view_employees("pilot")
    if len(data) == 0:
        print("no pilots found")
    else:
        for pilot in data:
            print(pilot)


def update_pilot():
    employee_id = int(input("enter pilot id: "))
    name = input("enter new pilot name: ")
    phone = input("enter new phone number: ")
    license_no = input("enter new license number: ")
    license_expiry = input("enter new license expiry date (yyyy-mm-dd): ")
    result = update_employee(employee_id, name, phone, license_no, license_expiry)

    if result > 0:
        print("pilot updated successfully")
    else:
        print("pilot not found")


def delete_pilot():
    employee_id = int(input("enter pilot id: "))

    result = delete_employee(employee_id)

    if result > 0:
        print("pilot deleted successfully")
    else:
        print("pilot not found")