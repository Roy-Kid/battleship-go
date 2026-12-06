"""Lesson 9 · Talk to a local game through its interface

Learning goal
A captain uses a session to give orders. Local and remote sessions accept the same
commands, but a remote reply takes time.

Predict before running
Before attacking, find the state that proves it is this captain's turn. When is a shot
result available?

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.session import LocalSession
from teaching.lessons.day06.practice import training_fleet
from teaching.lessons.day09.solution import Captain


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # Parentheses call the named function, method or class with the values inside them.
    # Quotes delimit text. Python treats the characters between them as a string value.
    session = LocalSession('Gold')
    # EDIT A — Replace (0, 0) with (4, 1).
    # A tuple keeps values in a fixed order. The comma groups the entries, for example a
    # column and row.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    target = (0, 0)
    # A dot looks up an attribute or method on the object to its left.
    report = Captain(session).deploy_and_fire(training_fleet(), target)
    print('Local session')
    print('Target:', target)
    print('Shot report:', report)
    # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
    # dictionary uses a key.
    print('My turn now:', session.state['my_turn'])


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
