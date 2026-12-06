"""Lesson 5 · The last new hit on a ship produces a sunk result

Learning goal
The board owns shot history. A shot can miss, hit, or sink a ship. A repeat is a
rejected action.

Predict before running
Aim twice at one cell. What should the second request change in the history and score?

Notation used below
- A dot looks up an attribute or method on the object to its left.
- A whole-number literal supplies an int, as used for cell counts and coordinates.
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
    # EDIT C — Change False to True and predict Scout's two new target cells.
    # In a call, name=value directs a value to that specific parameter.
    # True and False are Boolean values, useful for flags such as ship orientation.
    board.place(Scout(4, 1, vertical=False))
    # Quotes delimit text. Python treats the characters between them as a string value.
    message = 'Can you sink Scout in exactly two shots?'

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
            message = f"{(x, y)}: {result['kind'].upper()}"
        # except handles the listed exception types. An as name, when present, refers to the
        # caught exception.
        except ValueError as error:
            message = str(error)

    def draw(lab):
        # for takes one item at a time from the iterable and runs the body for that item.
        for ship in board.ships:
            lab.ship(ship)
        lab.shots(board.shot_report())
        stats = board.statistics()
        lab.panel(message, f"Hits: {stats['hits']}   Sunk: {stats['sunk']}", f"Score: {stats['score']}")

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    Lab('Sink the Scout', 'Click both ship cells and compare their markers.').run(draw, click=shoot)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
