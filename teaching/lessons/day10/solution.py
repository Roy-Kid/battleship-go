"""Lesson 10 · Reference implementation

Learning goal
A regression test gives the same inputs to the counter and compares the observed count
with the rule.

Predict before running
One shot succeeds and the same shot raises an exception. Trace the count if the update
runs before the board call.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- The right side of = is evaluated first. The target on the left receives that value.
"""

# from … import … brings selected names into this file so they can be used directly.
from unittest import TestCase

from teaching.board import Board


# class defines a new type. Indentation groups its methods and attributes.
class ShotCounter:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self):
        # A dot looks up an attribute or method on the object to its left.
        # Parentheses call the named function, method or class with the values inside them.
        self.board = Board()
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        self.count = 0

    def fire(self, x, y):
        result = self.board.receive_shot(x, y)
        # An augmented assignment combines the old value with the right operand and stores
        # the result in the target.
        # + adds numbers or joins compatible sequences, depending on the operands.
        self.count += 1
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        return result


# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class RepeatShotTest(TestCase):
    # At class indentation, assignment creates an attribute shared through the class. Here it
    # selects the model the test constructs.
    counter_type = ShotCounter

    def setUp(self):
        self.counter = self.counter_type()
        self.counter.fire(4, 5)
        # with enters a context and exits it at the end of the block, including when an
        # exception occurs.
        with self.assertRaises(ValueError):
            self.counter.fire(4, 5)
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # Quotes delimit text. Python treats the characters between them as a string value.
        print(f'Count after one valid shot and one repeat: {self.counter.count}')

    def test_count(self):
        self.assertEqual(self.counter.count, 1)
