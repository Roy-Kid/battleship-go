"""Lesson 7 · Add a computer opponent to the shared Match rules

Learning goal
Target selection has two steps: form the set of legal choices, then let the opponent
choose one.

Predict before running
On a two-by-two grid with three tried cells, how many possible choices remain?

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- Parentheses call the named function, method or class with the values inside them.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import argparse
# from … import … brings selected names into this file so they can be used directly.
from teaching.game import Game
from teaching.session import LocalSession
from teaching.opponent import ComputerOpponent


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # A dot looks up an attribute or method on the object to its left.
    # In a call, name=value directs a value to that specific parameter.
    parser = argparse.ArgumentParser(description=__doc__)
    # Quotes delimit text. Python treats the characters between them as a string value.
    parser.add_argument('--name', default='Captain')
    parser.add_argument('--smoke', action='store_true')
    args = parser.parse_args()

    opponent = ComputerOpponent()
    # EDIT C — Try a 1.2-second pause so you can see the turn change.
    # A decimal-point literal represents a floating-point number.
    session = LocalSession(args.name, opponent, delay=0.55)
    Game(session).run(smoke=args.smoke)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
