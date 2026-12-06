"""Lesson 8 · Pack a shot command into JSON text

Learning goal
A Shot carries a sender and a target. JSON text can travel to another process, which
rebuilds the data.

Predict before running
Follow (3, 4) from Python values into a message and back. Where is the value text, and
where is it a number?

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- Parentheses call the named function, method or class with the values inside them.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day08.solution import Shot


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # EDIT A — Change the destination from (4, 1) to (6, 2).
    # Quotes delimit text. Python treats the characters between them as a string value.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    shot = Shot('Scout', 4, 1)
    # A dot looks up an attribute or method on the object to its left.
    signal = shot.to_json()
    print('Shot:', shot)
    print('Radio: ', signal)
    print('Text type:', type(signal).__name__)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
