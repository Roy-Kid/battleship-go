"""Lesson 4 · Student exercise · Placement and collision checks

Learning goal
Board composes ship objects. To accept a placement it must check every occupied cell,
including the end of the hull.
Distinguish a cell (x, y) from a collection of cells. Test membership with in and
combine boundary and occupancy checks into a Boolean decision.

Predict before running
A horizontal Scout needs two cells. Predict whether a start in column 9 fits on a
ten-column board.

Notation used below
- Parentheses call the named function, method or class with the values inside them.
- Quotes delimit text. Python treats the characters between them as a string value.

Trace on paper
    occupied = {(4, 1), (5, 1)}
    (5, 1) in occupied
The expression is True. Would a different ship starting at (5, 1) overlap this one?
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board
from teaching.lessons.day04.scene import show
from teaching.lesson import run


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class PracticeBoard(Board):
    # def names a block of instructions. Its body runs when called. The colon and indentation
    # mark the body.
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Use for to visit cells, (x, y) to unpack each pair, and in to test membership. A set
    # stores unique occupied positions. Consider which ship to leave out before checking a
    # move.
    def can_place(self, ship):
        # TODO A: Use ship.cells(), self.inside(x, y) and self.ships.
        # TODO B: Keep the occupied cells of the other ships. The same ship may move.
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        # NotImplementedError marks an unfinished exercise. The message identifies the task
        # to complete.
        raise NotImplementedError('TODO A: Check that every cell is in bounds and free.')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # With F5, show receives the student implementation; --answer selects the reference.
    run(show, PracticeBoard, Board)
