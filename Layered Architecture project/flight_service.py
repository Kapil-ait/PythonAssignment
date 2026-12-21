from data_access.repositories import add_flight, view_flights

def add_new_flight():
    flight_no = input("enter flight number: ")
    source = input("enter source: ")
    destination = input("enter destination: ")
    departure = input("enter departure (yyyy-mm-dd hh:mm:ss): ")
    arrival = input("enter arrival (yyyy-mm-dd hh:mm:ss): ")

    add_flight(flight_no, source, destination, departure, arrival)
    print("flight added successfully")


def show_flights():
    data = view_flights()

    if len(data) == 0:
        print("no flights found")
    else:
        for flight in data:
            print(flight)