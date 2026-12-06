"""Lesson 2 · Select a board cell with a tuple

Learning goal
A coordinate identifies a cell. A ship knows its shape. The board decides whether the
whole shape fits.

Predict before running
A three-cell Cruiser starts at (3, 2). List its cells before and after a quarter-turn.

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.ship import Scout


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # EDIT A1/A2 — Change the starting cell, then save and restart.
    # A tuple keeps values in a fixed order. The comma groups the entries, for example a
    # column and row.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    position = (2, 3)
    # Parentheses call the named function, method or class with the values inside them.
    # * in a call unpacks an iterable into separate positional arguments, in order.
    scout = Scout(*position)

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(lab):
        # A dot looks up an attribute or method on the object to its left.
        position = (scout.x, scout.y)
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        lab.outline(position[0], position[1], (255, 255, 255))
        # Quotes delimit text. Python treats the characters between them as a string value.
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        lab.panel('Position tuple', f'position = {position}',
                  'First entry selects the column.', 'Second entry selects the row.')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # In a call, name=value directs a value to that specific parameter.
    Lab('01 Tuple selects a board cell', 'Click a cell to replace the tuple.', fps=60).run(draw, click=scout.move_to)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
