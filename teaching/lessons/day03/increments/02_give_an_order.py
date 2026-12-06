"""Lesson 3 · Give one object an order through a method

Learning goal
A class describes a kind of object. Each instance has its own attributes, even when two
ships share a method.

Predict before running
Trace scout.rotate(). Which object becomes self, and which ship keeps its direction?

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.ship import Scout


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # Parentheses call the named function, method or class with the values inside them.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    scout = Scout(4, 1)
    # EDIT B — Remove the # from the next line and run again.
    # scout.rotate()

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def order(key):
        # if evaluates its condition and runs the indented block when the result is true.
        # == compares values and gives a Boolean result.
        if key == 'r':
            # A dot looks up an attribute or method on the object to its left.
            scout.rotate()

    def draw(lab):
        # In a call, name=value directs a value to that specific parameter.
        # True and False are Boolean values, useful for flags such as ship orientation.
        lab.ship(scout, selected=True)
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        lab.panel('Which cell stays put?', f'Vertical: {scout.vertical}', f'Cells: {scout.cells()}')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    Lab('Give Scout an order', 'Press R to run the same method again.').run(
        draw, key=order)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
