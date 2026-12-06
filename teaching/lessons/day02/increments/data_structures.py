"""Lesson 2 · A ship in several collections

Learning goal
A coordinate identifies a cell. A ship knows its shape. The board decides whether the
whole shape fits.

Predict before running
A three-cell Cruiser starts at (3, 2). List its cells before and after a quarter-turn.

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.ship import Cruiser, Scout


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # A tuple keeps values in a fixed order. The comma groups the entries, for example a
    # column and row.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    position = (2, 3)
    # Parentheses call the named function, method or class with the values inside them.
    # * in a call unpacks an iterable into separate positional arguments, in order.
    scout = Scout(*position)
    # Square brackets build a list. A list remembers insertion order and can be changed.
    fleet = [scout, Cruiser(5, 6)]
    # Read the comprehension from its for clauses to its output expression. Any if clause
    # filters the items first.
    # A dot looks up an attribute or method on the object to its left.
    by_name = {ship.name: ship for ship in fleet}
    # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
    # dictionary uses a key.
    # Quotes delimit text. Python treats the characters between them as a string value.
    by_name['Scout'].move_to(4, 3)
    print('Position:', (scout.x, scout.y))
    print('Fleet:', [ship.name for ship in fleet])
    occupied = {cell for ship in fleet for cell in ship.cells()}
    print('Occupied:', sorted(occupied))
