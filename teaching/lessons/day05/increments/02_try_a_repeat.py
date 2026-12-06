"""Lesson 5 · Let the board remember a target and reject a repeat

Learning goal
The board owns shot history. A shot can miss, hit, or sink a ship. A repeat is a
rejected action.

Predict before running
Aim twice at one cell. What should the second request change in the history and score?

Notation used below
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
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
    # Quotes delimit text. Python treats the characters between them as a string value.
    message = 'Click the same cell twice.'
    # EDIT B — Change the first recorded target to (0, 1).
    board.receive_shot(0, 0)

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def shoot(x, y):
        # nonlocal makes assignment update the binding in the enclosing function.
        nonlocal message
        # try encloses work that may raise. If an exception occurs, execution jumps to a
        # matching handler.
        try:
            result = board.receive_shot(x, y)
            # An f-string evaluates the expressions in braces and inserts their values into
            # the text.
            # value[key] reads or updates one entry. A sequence uses an index starting at
            # zero; a dictionary uses a key.
            message = f"{(x, y)}: {result['kind']}"
        # except handles the listed exception types. An as name, when present, refers to the
        # caught exception.
        except ValueError as error:
            message = str(error)

    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        for ship in board.ships:
            lab.ship(ship)
        lab.shots(board.shot_report())
        lab.panel(message, f"Recorded shots: {len(board.targeted_cells)}",
                  'A repeat leaves the recorded count alone.')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # In a call, name=value directs a value to that specific parameter.
    Lab('Already tried?', 'Click the pre-marked cell. Then click a fresh water cell.').run(draw, click=shoot)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
