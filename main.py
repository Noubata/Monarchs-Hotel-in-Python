from hotel import Hotel

def main():
    hotel = Hotel()

    hotel.add_room(101, "Single", 10000)
    hotel.add_room(102, "Single", 10000)
    hotel.add_room(201, "Double", 15000)
    hotel.add_room(301, "Suite", 25000)

    while True:
        print("""
===== MONARCHS HOTEL =====
1. View Available Rooms
2. Book a Room
3. Cancel Reservation
4. Admin Login
5. Exit
""")
        choice = input("Choose: ")

        if choice == "1":
            hotel.view_available_rooms()

        elif choice == "2":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            rtype = input("Room Type (Single/Double/Suite): ")
            nights = int(input("Nights: "))
            hotel.book_room(name, phone, email, rtype, nights)

        elif choice == "3":
            ref = input("Enter reference: ")
            hotel.cancel_reservation(ref)

        elif choice == "4":
            hotel.admin_login()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")

main()