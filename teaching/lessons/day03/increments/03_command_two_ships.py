"""Lesson 3 · Two instances of the same class take separate orders

Learning goal
A class describes a kind of object. Each instance has its own attributes, even when two
ships share a method.

Predict before running
Trace scout.rotate(). Which object becomes self, and which ship keeps its direction?

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.ship import Scout, Cruiser


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # Parentheses call the named function, method or class with the values inside them.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    scout = Scout(4, 1)
    # In a call, name=value directs a value to that specific parameter.
    # True and False are Boolean values, useful for flags such as ship orientation.
    cruiser = Cruiser(6, 2, vertical=True)
    # Square brackets build a list. A list remembers insertion order and can be changed.
    fleet = [scout, cruiser]
    # EDIT C — Change 0 to 1. The first R press should turn Cruiser.
    selected = 0

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def order(key):
        # nonlocal makes assignment update the binding in the enclosing function.
        nonlocal selected
        # if evaluates its condition and runs the indented block when the result is true.
        # in tests membership in a collection. In a dictionary it checks the keys.
        if key in ('1', '2'):
            # - subtracts the right operand from the left.
            selected = int(key) - 1
        # == compares values and gives a Boolean result.
        if key == 'r':
            # A dot looks up an attribute or method on the object to its left.
            # value[key] reads or updates one entry. A sequence uses an index starting at
            # zero; a dictionary uses a key.
            fleet[selected].rotate()

    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        # Comma-separated targets unpack values in order. Match each target to the value in
        # the same position.
        # enumerate pairs each item with its index, starting at zero by default.
        for i, ship in enumerate(fleet):
            lab.ship(ship, selected=i == selected)
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        lab.panel(f'Orders go to {fleet[selected].name}',
                  f'Scout: {scout.cells()}', f'Cruiser: {cruiser.cells()}')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    Lab('Command two ships', 'Press 1 or 2 to select a ship. R gives the turn order.').run(draw, key=order)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
