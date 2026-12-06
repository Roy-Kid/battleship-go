"""Lesson 10 · Turn a prediction about the board into an assertion

Learning goal
A regression test gives the same inputs to the counter and compares the observed count
with the rule.

Predict before running
One shot succeeds and the same shot raises an exception. Trace the count if the update
runs before the board call.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board
from teaching.ship import Scout


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # The right side of = is evaluated first. The target on the left receives that value.
    # Parentheses call the named function, method or class with the values inside them.
    board = Board()
    # A dot looks up an attribute or method on the object to its left.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    board.place(Scout(4, 1))
    first = board.receive_shot(4, 1)
    # EDIT A — First try 'sunk' instead of 'hit' and read the error.
    # Quotes delimit text. Python treats the characters between them as a string value.
    expected = 'hit'
    # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
    # dictionary uses a key.
    actual = first['kind']
    # An f-string evaluates the expressions in braces and inserts their values into the text.
    print(f'Expected {expected}; board reported {actual}.')
    # assert checks a prediction. A false condition raises AssertionError; an optional
    # message explains the failure.
    # == compares values and gives a Boolean result.
    assert actual == expected
    print('PASS: first shot')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
