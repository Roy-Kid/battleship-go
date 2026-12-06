"""Day 5 · Ask the board for an effect instead of changing its shot history."""
from teaching.board import Board
from teaching.lessons.day05.scene import show
from teaching.lesson import run


class PracticeBoard(Board):
    def shot_result(self, target):
        # TODO A: Use self.ships and self.targeted_cells.
        # Return {'kind': 'miss', 'ship': None} for water.
        # TODO B: For a ship, return 'hit' or 'sunk' with its name. Count the current target.
        raise NotImplementedError('TODO A: Classify the target as miss, hit or sunk.')


if __name__ == '__main__':
    run(show, PracticeBoard, Board)
