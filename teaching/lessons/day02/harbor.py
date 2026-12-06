from teaching.board import Board


class Harbor:
    def __init__(self, *ships):
        self.board = Board()
        for ship in ships:
            if not self.board.place(ship):
                raise ValueError(f'Cannot place {ship.name}')
        self.selected = 0
        self.notice = ''

    def click(self, x, y):
        ship = self.board.ships[self.selected]
        ship.move_to(x, y)
        self.place(ship)

    def place(self, ship):
        self.notice = 'Accepted' if self.board.place(ship) else 'Outside the board or overlapping'

    def key(self, key):
        if key in ('1', '2') and int(key) <= len(self.board.ships):
            self.selected = int(key) - 1
        elif key == 'r':
            ship = self.board.ships[self.selected]
            ship.rotate()
            self.place(ship)

    def draw(self, lab):
        for index, ship in enumerate(self.board.ships):
            lab.ship(ship, selected=index == self.selected)
        current = self.board.ships[self.selected]
        lab.panel(current.name, f'Position: {(current.x, current.y)}',
                  f'Occupied cells: {current.cells()}', self.notice)
