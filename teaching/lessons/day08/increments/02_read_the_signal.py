"""Lesson 8 · Unpack JSON text into a usable command

Learning goal
A Shot carries a sender and a target. JSON text can travel to another process, which
rebuilds the data.

Predict before running
Follow (3, 4) from Python values into a message and back. Where is the value text, and
where is it a number?
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day08.solution import Shot


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # EDIT B — Change 6 to 8 inside the text. Keep the double quotes.
    # The right side of = is evaluated first. The target on the left receives that value.
    # Quotes delimit text. Python treats the characters between them as a string value.
    signal = '{"action": "attack", "name": "Scout", "x": 6, "y": 2}'
    # Parentheses call the named function, method or class with the values inside them.
    # A dot looks up an attribute or method on the object to its left.
    shot = Shot.from_json(signal)
    # A tuple keeps values in a fixed order. The comma groups the entries, for example a
    # column and row.
    target = (shot.x, shot.y)
    print('Received:', signal)
    print('Decoded target:', target)
    print('Decoded x type:', type(shot.x).__name__)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
