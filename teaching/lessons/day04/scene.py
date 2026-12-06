"""Lesson 4 · Try moving a Scout near a Cruiser or off the edge

Learning goal
Board composes ship objects. To accept a placement it must check every occupied cell,
including the end of the hull.

Predict before running
A horizontal Scout needs two cells. Predict whether a start in column 9 fits on a
ten-column board.

Notation used below
- A dot looks up an attribute or method on the object to its left.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.ship import Cruiser, Scout


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def show(board_type, args):
    # The right side of = is evaluated first. The target on the left receives that value.
    # Parentheses call the named function, method or class with the values inside them.
    board = board_type()
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    # True and False are Boolean values, useful for flags such as ship orientation.
    board.place(Cruiser(6, 2, True))
    board.place(Scout(4, 1))
    edge = board.place(Scout(9, 1))
    overlap = board.place(Scout(5, 2))
    free = board.place(Scout(2, 3))
    # An f-string evaluates the expressions in braces and inserts their values into the text.
    # Quotes delimit text. Python treats the characters between them as a string value.
    print(f'Edge: {edge} · Overlap: {overlap} · Free space: {free}')

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        for ship in board.ships:
            lab.ship(ship)
        lab.panel(f'Edge: {edge}', f'Overlap: {overlap}', f'Free space: {free}')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # In a call, name=value directs a value to that specific parameter.
    Lab('Object composition', 'Predict which moves the board accepts.').run(
        draw, smoke=args.smoke
    )
