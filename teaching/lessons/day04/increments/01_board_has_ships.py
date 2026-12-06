"""Lesson 4 · A Board object contains Ship objects

Learning goal
Board composes ship objects. To accept a placement it must check every occupied cell,
including the end of the hull.

Predict before running
A horizontal Scout needs two cells. Predict whether a start in column 9 fits on a
ten-column board.

Notation used below
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout, Cruiser


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # The right side of = is evaluated first. The target on the left receives that value.
    # Parentheses call the named function, method or class with the values inside them.
    board = Board()
    # A dot looks up an attribute or method on the object to its left.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    board.place(Scout(4, 1))
    # EDIT A — Remove the # to add a Cruiser to the same Board.
    # board.place(Cruiser(6, 2, vertical=True))

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        for ship in board.ships:
            lab.ship(ship)
        # * in a call unpacks an iterable into separate positional arguments, in order.
        # A generator expression produces items on demand as its consumer asks for them.
        lab.panel('Board contains these ships', *(ship.name for ship in board.ships))

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    Lab('Build a harbor', 'Add Cruiser and count the ships on screen.').run(draw)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
