"""Lesson 7 · Filter tried cells out of the computer's candidate list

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
from teaching.board import SIZE
from teaching.opponent import ComputerOpponent


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # A dot looks up an attribute or method on the object to its left.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    cpu = ComputerOpponent(random.Random(7))
    # EDIT B — Change (0, 0) to (9, 9) and find the new water marker.
    # Braces around individual values build a set. Each distinct value occurs only once.
    # A tuple keeps values in a fixed order. The comma groups the entries, for example a
    # column and row.
    tried = {(0, 0)}
    # None represents the absence of a value. It is distinct from zero or an empty string.
    last = None

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def pick(key):
        # nonlocal makes assignment update the binding in the enclosing function.
        nonlocal last
        # if evaluates its condition and runs the indented block when the result is true.
        # and evaluates the right operand only if the left one is truthy.
        # == compares values and gives a Boolean result.
        # < and > compare ordered values. Adding = includes the endpoint.
        # * between operands multiplies numbers or repeats a sequence.
        if key == 'space' and len(tried) < SIZE * SIZE:
            last = cpu.choose_target(tried)
            tried.add(last)

    def draw(lab):
        # Read the comprehension from its for clauses to its output expression. Any if clause
        # filters the items first.
        # A dictionary pairs keys with values. The colon separates each key from its value.
        # Comma-separated targets unpack values in order. Match each target to the value in
        # the same position.
        lab.shots([(x, y, {'kind': 'miss'}) for x, y in tried])
        # is not checks that two references point to different objects.
        if last is not None:
            # * in a call unpacks an iterable into separate positional arguments, in order.
            lab.outline(*last)
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # - subtracts the right operand from the left.
        lab.panel('Search the grid for untried cells', f'Tried: {len(tried)}',
                  f'Last pick: {last}', f'Candidates remaining: {SIZE * SIZE - len(tried)}')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # In a call, name=value directs a value to that specific parameter.
    Lab('Cross off tried cells', 'Press Space repeatedly and watch the remaining count.').run(draw, key=pick)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
