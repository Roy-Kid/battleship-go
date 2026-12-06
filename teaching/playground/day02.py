"""Day 2 · Move from a coordinate to a record and then a fleet."""
from teaching.board import Board
from teaching.ship import Cruiser, Scout
from teaching.lessons.day02.solution import StartingBoard
from teaching.lesson import run
from teaching.lessons.day02.scene import show


class PracticeBoard(Board):
    def __init__(self):
        super().__init__()
        # TODO A: Change the starting cell.
        position = (2, 3)
        # TODO B: Construct a vertical Cruiser.
        self.place(Cruiser(*position, vertical=False))
        # TODO C: Construct a Scout and place it on this board.


if __name__ == '__main__':
    run(show, PracticeBoard, StartingBoard)
