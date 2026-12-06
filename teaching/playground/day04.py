"""Day 4 · A board contains ships and decides where they fit."""
from teaching.board import Board
from teaching.lessons.day04.scene import show
from teaching.lesson import run


class PracticeBoard(Board):
    def can_place(self, ship):
        # TODO A: Use ship.cells(), self.inside(x, y) and self.ships.
        # TODO B: Keep the occupied cells of the other ships. The same ship may move.
        raise NotImplementedError('TODO A: Check that every cell is in bounds and free.')


if __name__ == '__main__':
    run(show, PracticeBoard, Board)
