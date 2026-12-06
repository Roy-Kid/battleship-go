"""Lesson 2 · The classroom scenario

Learning goal
A coordinate identifies a cell. A ship knows its shape. The board decides whether the
whole shape fits.

Predict before running
A three-cell Cruiser starts at (3, 2). List its cells before and after a quarter-turn.

Notation used below
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def show(board_type, args):
    # The right side of = is evaluated first. The target on the left receives that value.
    # Parentheses call the named function, method or class with the values inside them.
    board = board_type()

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        # A dot looks up an attribute or method on the object to its left.
        for ship in board.ships:
            lab.ship(ship)
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # * in a call unpacks an iterable into separate positional arguments, in order.
        # A generator expression produces items on demand as its consumer asks for them.
        lab.panel(f'Ships: {len(board.ships)}',
                  *(f'{s.name}: {s.cells()}' for s in board.ships))

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # In a call, name=value directs a value to that specific parameter.
    Lab('Fleet', 'Edit the fleet, save, and run again.').run(draw, smoke=args.smoke)
