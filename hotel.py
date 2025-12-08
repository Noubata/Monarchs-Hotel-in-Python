from .room import Room
from .guest import Guest
from .reservation import Reservation
from .admin import Admin


class Hotel:
    def __init__(self):
        self.rooms = []
        self.reservations = []
        self.admin = None

    def add_room(self, number, room_type, price):
        room = Room(number, room_type, price)
        self.rooms.append(room)
        print(f"Room {number} added successfully.")

    def view_all_rooms(self):
        print("\nAll Rooms:")
        for room in self.rooms:
            status = "Available" if room.is_available else "Occupied"
            if room.is_maintenance:
                status = "Maintenance"
            print(f"Room {room.number} | {room.type} | ₦{room.price} | {status}")

    def view_available_rooms(self):
        print("\nAvailable Rooms:")
        for room in self.rooms:
            if room.is_available and not room.is_maintenance:
                print(f"Room {room.number} | {room.type} | ₦{room.price}")

    def book_room(self, name, phone, email, room_type, nights):
        for room in self.rooms:
            if room.type == room_type and room.is_available and not room.is_maintenance:
                guest = Guest(name, phone, email)
                reservation = Reservation(guest, room, nights)

                room.is_available = False
                self.reservations.append(reservation)

                print("\nBooking Successful!")
                print(f"Guest: {guest.name}")
                print(f"Room Number: {room.number}")
                print(f"Room Type: {room.type}")
                print(f"Total Payment: ₦{reservation.total_price}")
                print(f"Reference Number: {reservation.reference}")
                return reservation.reference

        print("No rooms available for that type.")
        return None

    def cancel_reservation(self, ref):
        for aReservation in self.reservations:
            if aReservation.reference == ref:
                aReservation.room.is_available = True
                self.reservations.remove(aReservation)
                print(f"Reservation {ref} cancelled. Room {aReservation.room.number} is now available.")
                return
        print("Reservation not found.")

    def view_all_reservations(self):
        print("\nAll Reservations:")
        for aReservation in self.reservations:
            print(f"{aReservation.reference} | Room {aReservation.room.number} | Guest: {aReservation.guest.name} | ₦{aReservation.total_price}")

    def mark_maintenance(self, room_number):
        for room in self.rooms:
            if room.number == room_number:
                room.is_maintenance = True
                room.is_available = False
                print(f"Room {room_number} marked for maintenance.")
                return
        print("Room not found.")

    def admin_login(self):
        print("\n---- ADMIN LOGIN ----")
        username = input("Username: ")
        password = input("Password: ")

        if self.admin.login(username, password):
            print("Login successful.\n")
            self.admin_menu()
        else:
            print("Invalid credentials.")

    def admin_menu(self):
        while True:
            print("""
---- ADMIN MENU ----
1. View All Rooms
2. View All Reservations
3. Add Room
4. Mark Room for Maintenance
5. Logout
""")
            choice = input("Choose: ")

            if choice == "1":
                self.view_all_rooms()
            elif choice == "2":
                self.view_all_reservations()
            elif choice == "3":
                num = int(input("Room Number: "))
                rtype = input("Room Type: ")
                price = int(input("Price: "))
                self.add_room(num, rtype, price)
            elif choice == "4":
                num = int(input("Room to mark: "))
                self.mark_maintenance(num)
            elif choice == "5":
                break
            else:
                print("Invalid option.")
