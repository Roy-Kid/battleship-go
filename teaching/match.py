"""Match phases and turns

Learning goal
Follow two players from joining through placement. Locate the state change that permits
the first attack.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- Parentheses call the named function, method or class with the values inside them.
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board


# class defines a new type. Indentation groups its methods and attributes.
class Player:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self, name):
        # The right side of = is evaluated first. The target on the left receives that value.
        # A dot looks up an attribute or method on the object to its left.
        self.name = name
        # None represents the absence of a value. It is distinct from zero or an empty
        # string.
        self.board = None
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        self.wins = 0

    # @property lets callers read a calculated value using attribute syntax, without
    # parentheses.
    @property
    def ready(self):
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        # is not checks that two references point to different objects.
        return self.board is not None

    def summary(self, target, won):
        # A if condition else B is an expression: it evaluates just the chosen branch and
        # supplies that value.
        # and evaluates the right operand only if the left one is truthy.
        stats = target.board.statistics() if target and target.ready else Board().statistics()
        # if evaluates its condition and runs the indented block when the result is true.
        if won:
            # An augmented assignment combines the old value with the right operand and
            # stores the result in the target.
            # value[key] reads or updates one entry. A sequence uses an index starting at
            # zero; a dictionary uses a key.
            # + adds numbers or joins compatible sequences, depending on the operands.
            stats['score'] += 100
        # A dictionary pairs keys with values. The colon separates each key from its value.
        # Inside a dictionary, **mapping copies its entries into the new dictionary. Later
        # values win if keys repeat.
        return {'name': self.name, 'ready': self.ready, 'wins': self.wins, **stats}


class Match:
    def __init__(self):
        self._players = {}
        self.phase = 'lobby'
        self.turn = None
        self.winner = None
        self.round = 1
        # Square brackets build a list. A list remembers insertion order and can be changed.
        self._log = []
        self._votes = set()

    @property
    def names(self):
        # A generator expression produces items on demand as its consumer asks for them.
        return tuple(player.name for player in self._players.values())

    def join(self, identity, name):
        # or evaluates the right operand only if the left one is falsy.
        # < and > compare ordered values. Adding = includes the endpoint.
        # != is true when the two values differ.
        # in tests membership in a collection. In a dictionary it checks the keys.
        if len(self._players) >= 2 or self.phase != 'lobby' or identity in self._players:
            # raise interrupts normal execution with an exception. A matching except block
            # can handle it.
            raise ValueError('Room is full. Wait for both players to leave.')
        # not reverses the truth value of the expression that follows.
        if not isinstance(name, str) or not name.strip() or len(name) > 16:
            raise ValueError('Name must contain 1 to 16 characters.')
        # any stops as soon as one item is truthy. With no matches its result is False.
        # == compares values and gives a Boolean result.
        if any(player.name == name for player in self._players.values()):
            raise ValueError('This name is already in use.')
        self._players[identity] = Player(name)
        if len(self._players) == 2:
            self.phase = 'placement'

    def ready(self, identity, fleet):
        player = self._players.get(identity)
        # is checks whether the two references point to the very same object.
        if player is None or self.phase != 'placement' or player.ready:
            raise ValueError('Fleet is already locked or placement is unavailable.')
        board = Board()
        seen = set()
        # for takes one item at a time from the iterable and runs the body for that item.
        for ship in fleet:
            if ship.name in seen or not board.place(ship):
                raise ValueError('Duplicate, overlapping or out-of-bounds ship.')
            seen.add(ship.name)
        if not board.complete:
            raise ValueError('Place all three ships first.')
        player.board = board
        # all asks whether every item passes its check. It stops at the first false value.
        if all(player.ready for player in self._players.values()):
            self.phase = 'battle'
            # - subtracts the right operand from the left.
            # % returns the remainder. With a positive grid size this can wrap a position
            # into range.
            self.turn = list(self._players)[(self.round - 1) % 2]
            self._log = ['Battle started.']

    def attack(self, identity, x, y):
        if self.phase != 'battle' or self.turn != identity:
            raise ValueError('Wait for your turn.')
        enemy_id = self.next_player(identity)
        target = self._players[enemy_id].board
        result = target.receive_shot(x, y)
        name = self._players[identity].name
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        self._log.append(f"{name}: {chr(65 + x)}{y + 1} — {result['kind']}")
        # A colon inside brackets selects a slice. Its stop position is excluded.
        # A minus sign before a single value reverses its sign.
        self._log = self._log[-4:]
        if target.defeated:
            # Comma-separated targets unpack values in order. Match each target to the value
            # in the same position.
            # A tuple keeps values in a fixed order. The comma groups the entries, for
            # example a column and row.
            self.phase, self.winner, self.turn = 'finished', identity, None
            self._players[identity].wins += 1
        # else runs the alternative block when the previous conditions did not match.
        else:
            self.turn = enemy_id
        return result

    def previous_targets(self, identity):
        enemy = self._players.get(self.next_player(identity))
        return enemy.board.targeted_cells if enemy and enemy.ready else set()

    def rematch(self, identity):
        # not in is true for a value absent from the collection.
        if identity not in self._players or self.phase != 'finished':
            raise ValueError('Finish the current battle first.')
        self._votes.add(identity)
        if len(self._votes) == 2:
            for player in self._players.values():
                player.board = None
            self.round += 1
            self.phase, self.winner, self.turn = 'placement', None, None
            self._votes.clear()
            self._log = []

    def leave(self, identity):
        if identity in self._players:
            # del removes the selected binding or collection entry.
            del self._players[identity]
            self.phase, self.turn = 'disconnected', None

    def view(self, identity):
        me = self._players[identity]
        enemy_id = self.next_player(identity)
        enemy = self._players.get(enemy_id)
        won = self.winner == identity
        return {
            'phase': self.phase,
            'round': self.round,
            'my_turn': self.turn == identity,
            'won': won,
            'me': me.summary(enemy, won),
            'enemy': enemy.summary(me, self.winner == enemy_id) if enemy else None,
            'fleet': me.board.ships if me.ready else (),
            'shots': enemy.board.shot_report() if enemy and enemy.ready else [],
            'incoming': me.board.shot_report() if me.ready else [],
            'log': self._log.copy(),
            'rematch_votes': len(self._votes),
            'voted_rematch': identity in self._votes,
        }

    @property
    def player_ids(self):
        return tuple(self._players)

    def next_player(self, identity):
        for other in self.player_ids:
            if other != identity:
                return other
        return None
