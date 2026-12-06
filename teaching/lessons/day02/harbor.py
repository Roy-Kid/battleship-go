"""Lesson 2 · Select, move and place ships

Learning goal
A coordinate identifies a cell. A ship knows its shape. The board decides whether the
whole shape fits.

Predict before running
A three-cell Cruiser starts at (3, 2). List its cells before and after a quarter-turn.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- The right side of = is evaluated first. The target on the left receives that value.
- Quotes delimit text. Python treats the characters between them as a string value.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board


# class defines a new type. Indentation groups its methods and attributes.
class Harbor:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    # A starred parameter collects extra positional arguments into a tuple.
    def __init__(self, *ships):
        # A dot looks up an attribute or method on the object to its left.
        # Parentheses call the named function, method or class with the values inside them.
        self.board = Board()
        # for takes one item at a time from the iterable and runs the body for that item.
        for ship in ships:
            # if evaluates its condition and runs the indented block when the result is true.
            # not reverses the truth value of the expression that follows.
            if not self.board.place(ship):
                # raise interrupts normal execution with an exception. A matching except
                # block can handle it.
                # An f-string evaluates the expressions in braces and inserts their values
                # into the text.
                raise ValueError(f'Cannot place {ship.name}')
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        self.selected = 0
        self.notice = ''

    def click(self, x, y):
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        ship = self.board.ships[self.selected]
        ship.move_to(x, y)
        self.place(ship)

    def place(self, ship):
        # A if condition else B is an expression: it evaluates just the chosen branch and
        # supplies that value.
        self.notice = 'Accepted' if self.board.place(ship) else 'Outside the board or overlapping'

    def key(self, key):
        # and evaluates the right operand only if the left one is truthy.
        # in tests membership in a collection. In a dictionary it checks the keys.
        # < and > compare ordered values. Adding = includes the endpoint.
        if key in ('1', '2') and int(key) <= len(self.board.ships):
            # - subtracts the right operand from the left.
            self.selected = int(key) - 1
        # elif tests the next condition only when the earlier branch did not match.
        # == compares values and gives a Boolean result.
        elif key == 'r':
            ship = self.board.ships[self.selected]
            ship.rotate()
            self.place(ship)

    def draw(self, lab):
        # Comma-separated targets unpack values in order. Match each target to the value in
        # the same position.
        # enumerate pairs each item with its index, starting at zero by default.
        for index, ship in enumerate(self.board.ships):
            # In a call, name=value directs a value to that specific parameter.
            lab.ship(ship, selected=index == self.selected)
        current = self.board.ships[self.selected]
        lab.panel(current.name, f'Position: {(current.x, current.y)}',
                  f'Occupied cells: {current.cells()}', self.notice)
