"""Choosing a fresh target

Learning goal
Trace which cells enter the candidate list. A coordinate already in tried must be
skipped.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- None represents the absence of a value. It is distinct from zero or an empty string.
- The right side of = is evaluated first. The target on the left receives that value.
- A dot looks up an attribute or method on the object to its left.
- Parentheses call the named function, method or class with the values inside them.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import random

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import SIZE


# class defines a new type. Indentation groups its methods and attributes.
class ComputerOpponent:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    # A default after = supplies the parameter value when the caller omits it.
    def __init__(self, rng=None):
        # A if condition else B is an expression: it evaluates just the chosen branch and
        # supplies that value.
        # is checks whether the two references point to the very same object.
        self.rng = random if rng is None else rng

    def choose_target(self, tried):
        # Square brackets build a list. A list remembers insertion order and can be changed.
        choices = []
        # for takes one item at a time from the iterable and runs the body for that item.
        # range produces successive integers and excludes the stop value. range(3) visits 0,
        # 1, 2.
        for y in range(SIZE):
            for x in range(SIZE):
                # A tuple keeps values in a fixed order. The comma groups the entries, for
                # example a column and row.
                cell = (x, y)
                # if evaluates its condition and runs the indented block when the result is
                # true.
                # not in is true for a value absent from the collection.
                # For cell = (2, 3), check whether that exact pair occurs in tried. Only
                # a fresh pair reaches append.
                if cell not in tried:
                    choices.append(cell)
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        return self.rng.choice(choices)
