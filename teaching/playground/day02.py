"""Lesson 2 · Student exercise · Building a fleet

Learning goal
A coordinate identifies a cell. A ship knows its shape. The board decides whether the
whole shape fits.
Start at position, unpack the coordinate with *, construct a Cruiser, then pass that
instance to place. Each pair of parentheses completes one call.

Predict before running
A three-cell Cruiser starts at (3, 2). List its cells before and after a quarter-turn.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- Parentheses call the named function, method or class with the values inside them.
- The right side of = is evaluated first. The target on the left receives that value.
- In a call, name=value directs a value to that specific parameter.

Trace on paper
    cell = (2, 3)
    cruiser = Cruiser(*cell)
The star passes 2 as x and 3 as y. Creating the ship is one action; placing it on a
board is another.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board
from teaching.ship import Cruiser, Scout
from teaching.lessons.day02.solution import StartingBoard
from teaching.lesson import run
from teaching.lessons.day02.scene import show


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class PracticeBoard(Board):
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self):
        # A dot looks up an attribute or method on the object to its left.
        # super() finds inherited behavior; calling its method uses the current instance.
        super().__init__()
        # TODO A: Change the starting cell.
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        position = (2, 3)
        # TODO B: Construct a vertical Cruiser.
        # * in a call unpacks an iterable into separate positional arguments, in order.
        # True and False are Boolean values, useful for flags such as ship orientation.
        # Read from the inside out. *position supplies two arguments; vertical=False names a
        # third. The resulting Cruiser becomes the argument to place.
        self.place(Cruiser(*position, vertical=False))
        # TODO C: Construct a Scout and place it on this board.


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # With F5, show receives the student implementation; --answer selects the reference.
    run(show, PracticeBoard, StartingBoard)
