import random

class Reservation:
    def __init__(self, guest, room, nights):
        self.guest = guest
        self.room = room
        self.nights = nights
        self.reference = "RES" + str(random.randint(1000, 9999))
        self.total_price = room.price * nights
