"""Lesson 5 · Student exercise · Hit, miss and sunk

Learning goal
The board owns shot history. A shot can miss, hit, or sink a ship. A repeat is a
rejected action.
Read each result by its dictionary keys. Distinguish the targeted cell from the history
that was recorded before this shot.

Predict before running
Aim twice at one cell. What should the second request change in the history and score?

Notation used below
- Parentheses call the named function, method or class with the values inside them.
- Quotes delimit text. Python treats the characters between them as a string value.

Trace on paper
    report = {"kind": "hit", "ship": "Scout"}
    report["kind"]
The lookup gives "hit". That field tells the view what happened without exposing the
board’s shot history.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board
from teaching.lessons.day05.scene import show
from teaching.lesson import run


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class PracticeBoard(Board):
    # def names a block of instructions. Its body runs when called. The colon and indentation
    # mark the body.
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # A dictionary such as {"kind": "miss", "ship": None} labels the fields of a report. Use
    # in to locate a target and all(...) to ask whether every required cell is accounted for.
    def shot_result(self, target):
        # TODO A: Use self.ships and self.targeted_cells.
        # Return {'kind': 'miss', 'ship': None} for water.
        # TODO B: For a ship, return 'hit' or 'sunk' with its name. Count the current target.
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        # NotImplementedError marks an unfinished exercise. The message identifies the task
        # to complete.
        raise NotImplementedError('TODO A: Classify the target as miss, hit or sunk.')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # With F5, show receives the student implementation; --answer selects the reference.
    run(show, PracticeBoard, Board)
