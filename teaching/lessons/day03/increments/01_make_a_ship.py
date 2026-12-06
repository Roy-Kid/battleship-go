"""Lesson 3 · Create a Ship from the same values used in Day 2's dictionary

Learning goal
A class describes a kind of object. Each instance has its own attributes, even when two
ships share a method.

Predict before running
Trace scout.rotate(). Which object becomes self, and which ship keeps its direction?

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- A dot looks up an attribute or method on the object to its left.
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.ship import Scout


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # EDIT A — Change the two starting coordinates from 4, 1 to 2, 3.
    # Parentheses call the named function, method or class with the values inside them.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    scout = Scout(4, 1)

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(lab):
        # In a call, name=value directs a value to that specific parameter.
        # True and False are Boolean values, useful for flags such as ship orientation.
        lab.ship(scout, selected=True)
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        lab.panel('One Ship object', f'Name: {scout.name}', f'Start: {(scout.x, scout.y)}',
                  f'Cells: {scout.cells()}')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    Lab('Make a Scout', 'Change the starting coordinates. Save and run again.').run(draw)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
