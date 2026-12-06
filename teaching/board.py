"""Board coordinates and placement

Learning goal
Compare the cells of a candidate with cells occupied by other ships. Trace what is
stored after a rejected move.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- Parentheses call the named function, method or class with the values inside them.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
- None represents the absence of a value. It is distinct from zero or an empty string.
"""

# from … import … brings selected names into this file so they can be used directly.
from copy import copy
# import loads a module. Use its name before a dot to reach the tools it supplies.
import random

from teaching.ship import FLEET

# The right side of = is evaluated first. The target on the left receives that value.
# A whole-number literal supplies an int, as used for cell counts and coordinates.
SIZE = 10


# class defines a new type. Indentation groups its methods and attributes.
class Board:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self):
        # A dot looks up an attribute or method on the object to its left.
        # A dictionary pairs keys with values. The colon separates each key from its value.
        self._ships = {}
        self._shots = {}

    # @property lets callers read a calculated value using attribute syntax, without
    # parentheses.
    @property
    def ships(self):
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        # A generator expression produces items on demand as its consumer asks for them.
        return tuple(copy(ship) for ship in self._ships.values())

    @property
    def complete(self):
        # == compares values and gives a Boolean result.
        return self._ships.keys() == FLEET.keys()

    def inside(self, x, y):
        # and evaluates the right operand only if the left one is truthy.
        # is checks whether the two references point to the very same object.
        # Chained comparisons require each neighboring comparison to be true.
        # < and > compare ordered values. Adding = includes the endpoint.
        return type(x) is int and type(y) is int and 0 <= x < SIZE and 0 <= y < SIZE

    def can_place(self, ship):
        # Read the comprehension from its for clauses to its output expression. Any if clause
        # filters the items first.
        # != is true when the two values differ.
        occupied = {cell for other in self.ships
                    if other.name != ship.name for cell in other.cells()}
        # all asks whether every item passes its check. It stops at the first false value.
        # not in is true for a value absent from the collection.
        # Comma-separated targets unpack values in order. Match each target to the value in
        # the same position.
        return all(self.inside(x, y) and (x, y) not in occupied for x, y in ship.cells())

    def place(self, ship):
        ship_type = FLEET.get(ship.name)
        # if evaluates its condition and runs the indented block when the result is true.
        # or evaluates the right operand only if the left one is falsy.
        # not reverses the truth value of the expression that follows.
        if self._shots or ship_type is None or not self.can_place(ship):
            # True and False are Boolean values, useful for flags such as ship orientation.
            return False
        expected = ship_type(0, 0)
        if (ship.width, ship.length) != (expected.width, expected.length):
            return False
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        self._ships[ship.name] = copy(ship)
        return True

    @property
    def defeated(self):
        # in tests membership in a collection. In a dictionary it checks the keys.
        return bool(self._ships) and all(
            cell in self._shots for ship in self._ships.values() for cell in ship.cells()
        )

    # @classmethod binds the class to cls. Calling cls(...) constructs an instance of the
    # class that received the call.
    @classmethod
    # A default after = supplies the parameter value when the caller omits it.
    def random_fleet(cls, rng=None):
        # A if condition else B is an expression: it evaluates just the chosen branch and
        # supplies that value.
        rng = random if rng is None else rng
        board = cls()
        # for takes one item at a time from the iterable and runs the body for that item.
        for ship_type in FLEET.values():
            # range produces successive integers and excludes the stop value. range(3) visits
            # 0, 1, 2.
            candidates = [ship_type(x, y, vertical)
                          for x in range(SIZE) for y in range(SIZE)
                          for vertical in (False, True)]
            choices = [ship for ship in candidates if board.can_place(ship)]
            board.place(rng.choice(choices))
        return board

    @property
    def targeted_cells(self):
        return set(self._shots)

    def receive_shot(self, x, y):
        if not self.inside(x, y):
            # raise interrupts normal execution with an exception. A matching except block
            # can handle it.
            # Quotes delimit text. Python treats the characters between them as a string
            # value.
            raise ValueError('Aim inside the board.')
        target = (x, y)
        # Reject a repeat before changing the board.
        if target in self._shots:
            raise ValueError('Already fired here. Choose another cell.')
        result = self.shot_result(target)
        self._shots[target] = result
        return result.copy()

    def shot_result(self, target):
        tried = self.targeted_cells
        for ship in self.ships:
            covered = ship.cells()
            if target in covered:
                sunk = all(cell == target or cell in tried for cell in covered)
                return {'kind': 'sunk' if sunk else 'hit', 'ship': ship.name}
        return {'kind': 'miss', 'ship': None}

    def shot_report(self):
        # Square brackets build a list. A list remembers insertion order and can be changed.
        return [[x, y, shot.copy()] for (x, y), shot in self._shots.items()]

    def statistics(self):
        shots = len(self._shots)
        hits = sum(shot['kind'] != 'miss' for shot in self._shots.values())
        sunk = sum(shot['kind'] == 'sunk' for shot in self._shots.values())
        # * between operands multiplies numbers or repeats a sequence.
        # / divides and produces a floating-point result.
        # + adds numbers or joins compatible sequences, depending on the operands.
        return {'shots': shots, 'hits': hits, 'sunk': sunk,
                'accuracy': round(100 * hits / shots) if shots else 0,
                'score': hits * 10 + sunk * 50}
