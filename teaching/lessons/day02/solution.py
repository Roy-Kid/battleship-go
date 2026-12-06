from teaching.board import Board
from teaching.ship import Cruiser, Scout


class StartingBoard(Board):
    def __init__(self):
        super().__init__()
        self.place(Cruiser(3, 2, vertical=True))
        self.place(Scout(6, 5))
