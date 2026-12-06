"""Ship geometry in board coordinates."""


class Ship:
    def __init__(self, name, x, y, width, length, vertical=False):
        self.name = name
        self.x = x
        self.y = y
        self.width = width
        self.length = length
        self.vertical = vertical

    def move_to(self, x, y):
        self.x, self.y = x, y

    def rotate(self):
        self.vertical = not self.vertical

    def cells(self):
        columns, rows = (self.width, self.length) if self.vertical else (self.length, self.width)
        return [(self.x + column, self.y + row)
                for row in range(rows) for column in range(columns)]


class Carrier(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Carrier', x, y, 1, 4, vertical)


class Cruiser(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Cruiser', x, y, 1, 3, vertical)


class Scout(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Scout', x, y, 1, 2, vertical)


FLEET = {'Carrier': Carrier, 'Cruiser': Cruiser, 'Scout': Scout}
