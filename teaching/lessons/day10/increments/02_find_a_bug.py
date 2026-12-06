"""Lesson 10 · A small display bug for students to reproduce and fix

Learning goal
A regression test gives the same inputs to the counter and compares the observed count
with the rule.

Predict before running
One shot succeeds and the same shot raises an exception. Trace the count if the update
runs before the board call.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board


# class defines a new type. Indentation groups its methods and attributes.
class ShotCounter:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self, board):
        # The right side of = is evaluated first. The target on the left receives that value.
        # A dot looks up an attribute or method on the object to its left.
        self.board = board
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        self.count = 0

    def shoot(self, x, y):
        # EDIT B — Move this line below receive_shot() so a repeat skips it.
        # An augmented assignment combines the old value with the right operand and stores
        # the result in the target.
        # + adds numbers or joins compatible sequences, depending on the operands.
        self.count += 1
        # Parentheses call the named function, method or class with the values inside them.
        self.board.receive_shot(x, y)


def main():
    counter = ShotCounter(Board())
    counter.shoot(4, 1)
    # try encloses work that may raise. If an exception occurs, execution jumps to a matching
    # handler.
    try:
        counter.shoot(4, 1)
    # except handles the listed exception types. An as name, when present, refers to the
    # caught exception.
    except ValueError:
        # Quotes delimit text. Python treats the characters between them as a string value.
        print('Board rejected the repeat.')
    expected = 1
    # An f-string evaluates the expressions in braces and inserts their values into the text.
    print(f'Expected counter: {expected}. Actual counter: {counter.count}.')
    # assert checks a prediction. A false condition raises AssertionError; an optional
    # message explains the failure.
    # == compares values and gives a Boolean result.
    assert counter.count == expected, 'The display counted a rejected shot.'
    print('PASS: the repeat leaves the count alone.')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
