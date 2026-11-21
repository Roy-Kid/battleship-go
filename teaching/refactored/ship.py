"""One ship knows where it starts and which cells it covers."""

LENGTHS = {'Carrier': 4, 'Cruiser': 3, 'Scout': 2}


class Ship:
    def __init__(self, name, x, y, vertical=False):
        self.name = name
        self.x = x
        self.y = y
        self.vertical = vertical

    @property
    def length(self):
        return LENGTHS[self.name]

    def move_to(self, x, y):
        self.x, self.y = x, y

    def rotate(self):
        self.vertical = not self.vertical

    def cells(self):
        if self.vertical:
            return [(self.x, self.y + step) for step in range(self.length)]
        return [(self.x + step, self.y) for step in range(self.length)]

    def copy(self):
        return Ship(self.name, self.x, self.y, self.vertical)

    def to_record(self):
        return {'name': self.name, 'x': self.x, 'y': self.y, 'vertical': self.vertical}

    @classmethod
    def from_record(cls, record):
        if not isinstance(record, dict) or not isinstance(record.get('name'), str):
            raise ValueError('Unknown ship.')
        name = record['name']
        if name not in LENGTHS:
            raise ValueError('Unknown ship.')
        x, y, vertical = record.get('x'), record.get('y'), record.get('vertical')
        if type(x) is not int or type(y) is not int or type(vertical) is not bool:
            raise ValueError('Invalid ship coordinates.')
        return cls(name, x, y, vertical)
