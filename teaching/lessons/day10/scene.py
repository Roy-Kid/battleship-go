"""Lesson 10 · The classroom scenario

Learning goal
A regression test gives the same inputs to the counter and compares the observed count
with the rule.

Predict before running
One shot succeeds and the same shot raises an exception. Trace the count if the update
runs before the board call.

Notation used below
- Parentheses call the named function, method or class with the values inside them.
"""

# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def show(test_type, args):
    # A dot looks up an attribute or method on the object to its left.
    # Quotes delimit text. Python treats the characters between them as a string value.
    test_type('test_count').debug()
    print('PASS')
