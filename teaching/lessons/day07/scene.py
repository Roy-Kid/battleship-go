"""Lesson 7 · Run the student's target selection in a local game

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
import random

# from … import … brings selected names into this file so they can be used directly.
from teaching.game import Game
from teaching.session import LocalSession


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def show(opponent_type, args):
    # A dot looks up an attribute or method on the object to its left.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    opponent = opponent_type(random.Random(7))
    tried = set()
    # for takes one item at a time from the iterable and runs the body for that item.
    # The loop variable _ still receives each value. The name signals that this loop only
    # needs the repetitions.
    # range produces successive integers and excludes the stop value. range(3) visits 0, 1,
    # 2.
    for _ in range(3):
        cell = opponent.choose_target(tried)
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # Quotes delimit text. Python treats the characters between them as a string value.
        print(f'Target: {cell}')
        # if evaluates its condition and runs the indented block when the result is true.
        # in tests membership in a collection. In a dictionary it checks the keys.
        if cell in tried:
            print('A target repeated. Check the candidate list.')
            # return immediately ends this call and hands the result back to its caller. A
            # bare return hands back None.
            return
        tried.add(cell)
    # In a call, name=value directs a value to that specific parameter.
    Game(LocalSession('Captain', opponent)).run(smoke=args.smoke)
