"""Lesson 2 · Reference implementation

Learning goal
A coordinate identifies a cell. A ship knows its shape. The board decides whether the
whole shape fits.

Predict before running
A three-cell Cruiser starts at (3, 2). List its cells before and after a quarter-turn.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- Parentheses call the named function, method or class with the values inside them.
- A whole-number literal supplies an int, as used for cell counts and coordinates.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board
from teaching.ship import Cruiser, Scout


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class StartingBoard(Board):
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self):
        # A dot looks up an attribute or method on the object to its left.
        # super() finds inherited behavior; calling its method uses the current instance.
        super().__init__()
        # In a call, name=value directs a value to that specific parameter.
        # True and False are Boolean values, useful for flags such as ship orientation.
        self.place(Cruiser(3, 2, vertical=True))
        self.place(Scout(6, 5))
