"""Fleet geometry, measured in cells."""


class Ship:
    def __init__(self, name, x, y, width, length, vertical=False):
        self.name = name
        self.x = x
        self.y = y
        self.width = width
        self.length = length
        self.vertical = vertical

    @property
    def size(self):
        return (self.width, self.length) if self.vertical else (self.length, self.width)

    def move_to(self, x, y):
        self.x, self.y = x, y

    def rotate(self):
        self.vertical = not self.vertical

    def cells(self):
        columns, rows = self.size
        return {(self.x + column, self.y + row)
                for row in range(rows) for column in range(columns)}


class Battleship(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Battleship', x, y, 1, 11, vertical)


class Cruiser(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Cruiser', x, y, 1, 7, vertical)


class Destroyer(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Destroyer', x, y, 1, 5, vertical)


class RescueShip(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Rescue Ship', x, y, 1, 5, vertical)


class Submarine(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Submarine', x, y, 1, 7, vertical)


FLEET = {ship_type(0, 0).name: ship_type for ship_type in
         (RescueShip, Battleship, Cruiser, Destroyer, Submarine)}
