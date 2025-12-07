class Room:
    def __init__(self, number, room_type, price):
        self.number = number
        self.type = room_type
        self.price = price
        self.is_available = True
        self.is_maintenance = False
