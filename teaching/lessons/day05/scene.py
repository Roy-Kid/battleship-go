"""Lesson 5 · Observe three shot outcomes and a rejected repeat

Learning goal
The board owns shot history. A shot can miss, hit, or sink a ship. A repeat is a
rejected action.

Predict before running
Aim twice at one cell. What should the second request change in the history and score?

Notation used below
- Quotes delimit text. Python treats the characters between them as a string value.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.ship import Scout


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def show(board_type, args):
    # The right side of = is evaluated first. The target on the left receives that value.
    # Parentheses call the named function, method or class with the values inside them.
    board = board_type()
    # A dot looks up an attribute or method on the object to its left.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    board.place(Scout(4, 4))
    # Read the comprehension from its for clauses to its output expression. Any if clause
    # filters the items first.
    # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
    # dictionary uses a key.
    # * in a call unpacks an iterable into separate positional arguments, in order.
    results = [board.receive_shot(*cell)['kind'] for cell in ((1, 1), (4, 4), (5, 4))]
    # try encloses work that may raise. If an exception occurs, execution jumps to a matching
    # handler.
    try:
        board.receive_shot(4, 4)
    # except handles the listed exception types. An as name, when present, refers to the
    # caught exception.
    except ValueError as repeat:
        results.append(str(repeat))
    # In a call, name=value directs a value to that specific parameter.
    print(*results, sep=' | ')

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(lab):
        lab.ship(board.ships[0])
        lab.shots(board.shot_report())
        lab.panel(*results)

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    Lab('Encapsulation', 'The board owns the record of incoming shots.').run(
        draw, smoke=args.smoke
    )
