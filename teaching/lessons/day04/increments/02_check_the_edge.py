"""Lesson 4 · Let the board decide whether a candidate fits

Learning goal
Board composes ship objects. To accept a placement it must check every occupied cell,
including the end of the hull.

Predict before running
A horizontal Scout needs two cells. Predict whether a start in column 9 fits on a
ten-column board.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # The right side of = is evaluated first. The target on the left receives that value.
    # Parentheses call the named function, method or class with the values inside them.
    board = Board()
    # A dot looks up an attribute or method on the object to its left.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    board.place(Scout(4, 1))
    # EDIT B — Change this test from (9, 1) to (8, 1).
    # A tuple keeps values in a fixed order. The comma groups the entries, for example a
    # column and row.
    target = (9, 1)
    # Quotes delimit text. Python treats the characters between them as a string value.
    message = ''

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def try_place(x, y):
        # nonlocal makes assignment update the binding in the enclosing function.
        nonlocal target, message
        target = (x, y)
        candidate = Scout(x, y)
        # if evaluates its condition and runs the indented block when the result is true.
        if board.place(candidate):
            message = 'Accepted. Both cells fit.'
        # else runs the alternative block when the previous conditions did not match.
        else:
            message = 'Rejected. Scout keeps its old position.'

    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        for ship in board.ships:
            lab.ship(ship)
        # * in a call unpacks an iterable into separate positional arguments, in order.
        lab.outline(*target)
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        lab.panel('Scout needs TWO cells', f'Tried {target}', message,
                  f'Scout: {board.ships[0].cells()}')

    try_place(*target)
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # In a call, name=value directs a value to that specific parameter.
    Lab('Will Scout fit?', 'Click the last two columns and compare the outcomes.').run(draw, click=try_place)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
