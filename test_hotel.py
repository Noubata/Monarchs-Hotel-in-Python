import unittest

from HotelMonarchs.hotel import Hotel
from HotelMonarchs.admin import Admin
from HotelMonarchs.room import Room
from HotelMonarchs.guest import Guest
from HotelMonarchs.reservation import Reservation

class TestHotelSystem(unittest.TestCase):

    def setUp(self):
        self.hotel = Hotel()

    def test_that_I_can_create_rooms(self):
        room = Room(101, "Single", 10000)
        self.assertEqual(room.type, "Single")

    def test_that_I_can_register_guest(self):
        guest_creation = Guest("Beny", "08123", "beny@mail.com")
        self.assertEqual(guest_creation.name, "Beny")

    def test_that_admin_can_register(self):
        admin = Admin("boss", "123")
        self.assertEqual(admin.username, "boss")

    def test_that_I_can_book_room(self):
        self.hotel.add_room(101, "Single", 10000)
        ref = self.hotel.book_room(
            "John Doe", "0901", "john@example.com", "Single", 2
        )
        self.assertEqual(len(self.hotel.reservations), 1)
        self.assertFalse(self.hotel.rooms[0].is_available)
        self.assertIsNotNone(ref)

    def test_that_I_can_make_reservation(self):
        room = Room(101, "Single", 10000)
        guest = Guest("Alex", "0801", "alex@mail.com")
        reservation = Reservation(guest, room, 3)

        self.assertEqual(reservation.room.number, 101)
        self.assertEqual(reservation.guest.name, "Alex")
        self.assertEqual(reservation.nights, 3)
        self.assertEqual(reservation.total_price, 30000)
        self.assertTrue(reservation.reference.startswith("RES"))

    def test_that_I_can_mark_rooms_for_maintenance(self):
        self.hotel.add_room(101, "Single", 10000)
        self.hotel.mark_maintenance(101)
        room = self.hotel.rooms[0]
        self.assertTrue(room.is_maintenance)
        self.assertFalse(room.is_available)

    if __name__ == "__main__":
        unittest.main()
