"""Lesson 7 · Let the computer choose from a short list

Learning goal
Target selection has two steps: form the set of legal choices, then let the opponent
choose one.

Predict before running
On a two-by-two grid with three tried cells, how many possible choices remain?

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- Parentheses call the named function, method or class with the values inside them.
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import random
# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # A dot looks up an attribute or method on the object to its left.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    rng = random.Random(7)
    # EDIT A — Replace (4, 4) with (8, 2) in the list.
    # Square brackets build a list. A list remembers insertion order and can be changed.
    # A tuple keeps values in a fixed order. The comma groups the entries, for example a
    # column and row.
    choices = [(0, 0), (2, 3), (4, 4)]
    target = rng.choice(choices)

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def pick(key):
        # nonlocal makes assignment update the binding in the enclosing function.
        nonlocal target
        # if evaluates its condition and runs the indented block when the result is true.
        # == compares values and gives a Boolean result.
        if key == 'space':
            target = rng.choice(choices)

    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        for cell in choices:
            # * in a call unpacks an iterable into separate positional arguments, in order.
            lab.outline(*cell)
        # A dictionary pairs keys with values. The colon separates each key from its value.
        lab.shots([(*target, {'kind': 'sunk'})])
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        lab.panel('Choose one candidate', f'Choices: {choices}', f'Computer picked {target}')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # In a call, name=value directs a value to that specific parameter.
    Lab('Pick a target', 'Press Space a few times. Every pick comes from the list.').run(draw, key=pick)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
