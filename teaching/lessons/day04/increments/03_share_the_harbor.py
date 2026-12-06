"""Lesson 4 · Two ships share one board's placement rules

Learning goal
Board composes ship objects. To accept a placement it must check every occupied cell,
including the end of the hull.

Predict before running
A horizontal Scout needs two cells. Predict whether a start in column 9 fits on a
ten-column board.

Notation used below
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout, Cruiser, FLEET


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # The right side of = is evaluated first. The target on the left receives that value.
    # Parentheses call the named function, method or class with the values inside them.
    board = Board()
    # A dot looks up an attribute or method on the object to its left.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    board.place(Scout(4, 1))
    # In a call, name=value directs a value to that specific parameter.
    # True and False are Boolean values, useful for flags such as ship orientation.
    board.place(Cruiser(6, 2, vertical=True))
    # EDIT C — Change this to 'Cruiser' to give it the first move.
    # Quotes delimit text. Python treats the characters between them as a string value.
    chosen = 'Scout'
    message = 'Predict, then click.'

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def select(key):
        # nonlocal makes assignment update the binding in the enclosing function.
        nonlocal chosen
        # if evaluates its condition and runs the indented block when the result is true.
        # in tests membership in a collection. In a dictionary it checks the keys.
        if key in ('1', '2'):
            # A if condition else B is an expression: it evaluates just the chosen branch and
            # supplies that value.
            # == compares values and gives a Boolean result.
            chosen = 'Scout' if key == '1' else 'Cruiser'

    def try_place(x, y):
        nonlocal message
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        candidate = FLEET[chosen](x, y, vertical=chosen == 'Cruiser')
        if board.place(candidate):
            # An f-string evaluates the expressions in braces and inserts their values into
            # the text.
            message = f'{chosen} moved to {(x, y)}.'
        # else runs the alternative block when the previous conditions did not match.
        else:
            message = f'Cannot place {chosen} there.'

    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        for ship in board.ships:
            lab.ship(ship, selected=ship.name == chosen)
        lab.panel('Sharing the harbor', f'Selected: {chosen}', message,
                  'Try Scout at (5, 2) and then at (4, 5).')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    Lab('Share the harbor', 'Press 1 or 2 to choose. Click to try a new starting cell.').run(
        draw, click=try_place, key=select)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
