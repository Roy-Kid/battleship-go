"""Lesson 3 · Display the attributes of two instances after rotating just one

Learning goal
A class describes a kind of object. Each instance has its own attributes, even when two
ships share a method.

Predict before running
Trace scout.rotate(). Which object becomes self, and which ship keeps its direction?

Notation used below
- Parentheses call the named function, method or class with the values inside them.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab, LEFT, TOP


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def show(work, args):
    # The right side of = is evaluated first. The target on the left receives that value.
    # Comma-separated targets unpack values in order. Match each target to the value in the
    # same position.
    ship_type, cruiser_type = work
    # Quotes delimit text. Python treats the characters between them as a string value.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    scout = ship_type('Scout', 2, 4, 1, 2)
    cruiser = cruiser_type(6, 2)
    # A dot looks up an attribute or method on the object to its left.
    scout.rotate()

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        for ship in (scout, cruiser):
            # In a call, name=value directs a value to that specific parameter.
            lab.grid.ship((LEFT, TOP), ship.x, ship.y, ship.length, ship.vertical,
                          width=ship.width)
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        lab.panel(f'{scout.name}: {scout.vertical}', f'{cruiser.name}: {cruiser.vertical}')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    Lab('Classes and objects', 'Rotate one instance and compare their directions.').run(
        draw, smoke=args.smoke
    )
