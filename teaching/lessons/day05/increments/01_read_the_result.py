"""Lesson 5 · Ask a Board object to handle one shot

Learning goal
The board owns shot history. A shot can miss, hit, or sink a ship. A repeat is a
rejected action.

Predict before running
Aim twice at one cell. What should the second request change in the history and score?

Notation used below
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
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
    # EDIT A — Try (4, 1) in place of (0, 0).
    # A tuple keeps values in a fixed order. The comma groups the entries, for example a
    # column and row.
    target = (0, 0)
    # * in a call unpacks an iterable into separate positional arguments, in order.
    result = board.receive_shot(*target)

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        for ship in board.ships:
            lab.ship(ship)
        lab.shots(board.shot_report())
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        lab.panel(f'Shot at {target}', f"Result: {result['kind']}",
                  'Which cell would give a different result?')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    Lab('Hit or miss?', 'Change the target in Python. Save and run again.').run(draw)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
