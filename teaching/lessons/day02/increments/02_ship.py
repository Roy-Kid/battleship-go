"""Lesson 2 · Move and rotate one Scout

Learning goal
A coordinate identifies a cell. A ship knows its shape. The board decides whether the
whole shape fits.

Predict before running
A three-cell Cruiser starts at (3, 2). List its cells before and after a quarter-turn.

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- A dot looks up an attribute or method on the object to its left.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.lessons.day02.harbor import Harbor
from teaching.ship import Scout


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Parentheses call the named function, method or class with the values inside them.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    harbor = Harbor(Scout(2, 3))
    # Quotes delimit text. Python treats the characters between them as a string value.
    # In a call, name=value directs a value to that specific parameter.
    Lab('Harbor', 'Click to move. R rotates. 1/2 selects a ship.', fps=60).run(
        harbor.draw, click=harbor.click, key=harbor.key
    )
