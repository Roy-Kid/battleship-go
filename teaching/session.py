"""A local game session

Learning goal
Follow a player command into Match and track when the computer is allowed to take its
turn.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- A decimal-point literal represents a floating-point number.
- None represents the absence of a value. It is distinct from zero or an empty string.
- The right side of = is evaluated first. The target on the left receives that value.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import time

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board
from teaching.match import Match
from teaching.opponent import ComputerOpponent


# class defines a new type. Indentation groups its methods and attributes.
class LocalSession:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    # A default after = supplies the parameter value when the caller omits it.
    # A bare * in the parameter list makes the following parameters keyword-only.
    def __init__(self, name, opponent=None, *, delay=0.55):
        # A dot looks up an attribute or method on the object to its left.
        # Parentheses call the named function, method or class with the values inside them.
        self.match = Match()
        # Quotes delimit text. Python treats the characters between them as a string value.
        self.match.join('you', name)
        # A if condition else B is an expression: it evaluates just the chosen branch and
        # supplies that value.
        # != is true when the two values differ.
        self.match.join('cpu', 'Computer' if name != 'Computer' else 'Practice opponent')
        self.match.ready('cpu', Board.random_fleet().ships)
        # is checks whether the two references point to the very same object.
        self.opponent = ComputerOpponent() if opponent is None else opponent
        self.delay = delay
        self.error = ''
        # True and False are Boolean values, useful for flags such as ship orientation.
        self.fatal = False
        self.pending = set()
        self.due = None

    # @property lets callers read a calculated value using attribute syntax, without
    # parentheses.
    @property
    def state(self):
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        return self.match.view('you')

    def ready(self, fleet):
        return self._apply(self.match.ready, 'you', fleet)

    def attack(self, x, y):
        return self._apply(self.match.attack, 'you', x, y)

    def rematch(self):
        # if evaluates its condition and runs the indented block when the result is true.
        if self._apply(self.match.rematch, 'you'):
            self.match.rematch('cpu')
            self.match.ready('cpu', Board.random_fleet().ships)
            return True
        return False

    # A starred parameter collects extra positional arguments into a tuple.
    def _apply(self, action, *args):
        # try encloses work that may raise. If an exception occurs, execution jumps to a
        # matching handler.
        try:
            # * in a call unpacks an iterable into separate positional arguments, in order.
            action(*args)
        # except handles the listed exception types. An as name, when present, refers to the
        # caught exception.
        except ValueError as error:
            self.error = str(error)
            return False
        self.error = ''
        return True

    def tick(self):
        # or evaluates the right operand only if the left one is falsy.
        if self.match.phase != 'battle' or self.match.turn != 'cpu':
            self.due = None
            return
        now = time.monotonic()
        if self.due is None:
            # + adds numbers or joins compatible sequences, depending on the operands.
            self.due = now + self.delay
        # < and > compare ordered values. Adding = includes the endpoint.
        if now >= self.due:
            target = self.opponent.choose_target(self.match.previous_targets('cpu'))
            self.match.attack('cpu', *target)
            self.due = None

    def close(self):
        # pass is an empty statement. It satisfies the requirement for a block without
        # performing an action.
        pass
