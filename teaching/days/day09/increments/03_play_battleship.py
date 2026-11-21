"""The same Game runs against either session."""

# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

import random
import time
import json
import queue
import socket
import threading
import argparse
from teaching.refactored.game import Game

# READ — The game definitions used by this checkpoint are included here.
LENGTHS = {'Carrier': 4, 'Cruiser': 3, 'Scout': 2}


class Ship:
    def __init__(self, name, x, y, vertical=False):
        self.name = name
        self.x = x
        self.y = y
        self.vertical = vertical

    @property
    def length(self):
        return LENGTHS[self.name]

    def move_to(self, x, y):
        self.x, self.y = x, y

    def rotate(self):
        self.vertical = not self.vertical

    def cells(self):
        if self.vertical:
            return [(self.x, self.y + step) for step in range(self.length)]
        return [(self.x + step, self.y) for step in range(self.length)]

    def copy(self):
        return Ship(self.name, self.x, self.y, self.vertical)

    def to_record(self):
        return {'name': self.name, 'x': self.x, 'y': self.y, 'vertical': self.vertical}

    @classmethod
    def from_record(cls, record):
        if not isinstance(record, dict) or not isinstance(record.get('name'), str):
            raise ValueError('Unknown ship.')
        name = record['name']
        if name not in LENGTHS:
            raise ValueError('Unknown ship.')
        x, y, vertical = record.get('x'), record.get('y'), record.get('vertical')
        if type(x) is not int or type(y) is not int or type(vertical) is not bool:
            raise ValueError('Invalid ship coordinates.')
        return cls(name, x, y, vertical)


SIZE = 10


def cells_fit(proposed, occupied):
    return all(0 <= x < SIZE and 0 <= y < SIZE and (x, y) not in occupied
               for x, y in proposed)


class Board:
    def __init__(self):
        self._ships = {}
        self._shots = {}

    @property
    def ships(self):
        return tuple(ship.copy() for ship in self._ships.values())

    @property
    def complete(self):
        return len(self._ships) == len(LENGTHS)

    def inside(self, x, y):
        return 0 <= x < SIZE and 0 <= y < SIZE

    def can_place(self, ship):
        occupied = {cell for other in self._ships.values()
                    if other.name != ship.name for cell in other.cells()}
        return cells_fit(ship.cells(), occupied)

    def place(self, ship):
        if self._shots or not self.can_place(ship):
            return False
        self._ships[ship.name] = ship.copy()
        return True

    def fleet_records(self):
        return [ship.to_record() for ship in self._ships.values()]

    @classmethod
    def from_fleet(cls, records):
        if not isinstance(records, list) or len(records) != len(LENGTHS):
            raise ValueError('Place all three ships first.')
        board = cls()
        for record in records:
            ship = Ship.from_record(record)
            if ship.name in board._ships:
                raise ValueError('Duplicate ship.')
            if not board.place(ship):
                raise ValueError('Ships overlap or leave the board.')
        return board

    @classmethod
    def random_fleet(cls, rng=None):
        rng = random if rng is None else rng
        board = cls()
        for name in LENGTHS:
            candidates = [Ship(name, x, y, vertical)
                          for x in range(SIZE) for y in range(SIZE)
                          for vertical in (False, True)]
            choices = [ship for ship in candidates if board.can_place(ship)]
            board.place(rng.choice(choices))
        return board

    @property
    def targeted_cells(self):
        return set(self._shots)

    def receive_shot(self, x, y):
        if type(x) is not int or type(y) is not int or not self.inside(x, y):
            raise ValueError('Aim inside the board.')
        target = (x, y)
        # Reject a repeat before changing the board.
        if target in self._shots:
            raise ValueError('Already fired here. Choose another cell.')
        result = {'kind': 'miss', 'ship': None}
        for ship in self._ships.values():
            covered = ship.cells()
            if target in covered:
                result = {'kind': 'hit', 'ship': ship.name}
                if all(cell == target or cell in self._shots for cell in covered):
                    result['kind'] = 'sunk'
                break
        self._shots[target] = result
        return result.copy()

    def shot_report(self):
        return {f'{x},{y}': shot.copy() for (x, y), shot in self._shots.items()}

    def statistics(self):
        shots = len(self._shots)
        hits = sum(shot['kind'] != 'miss' for shot in self._shots.values())
        sunk = sum(shot['kind'] == 'sunk' for shot in self._shots.values())
        return {'shots': shots, 'hits': hits, 'sunk': sunk,
                'accuracy': round(100 * hits / shots) if shots else 0,
                'score': hits * 10 + sunk * 50}


class Player:
    def __init__(self, name):
        self.name = name
        self.board = None
        self.wins = 0

    @property
    def ready(self):
        return self.board is not None

    def summary(self, target, won):
        stats = target.board.statistics() if target and target.ready else Board().statistics()
        if won:
            stats['score'] += 100
        return {'name': self.name, 'ready': self.ready, 'wins': self.wins, **stats}


class Match:
    def __init__(self):
        self.players = {}
        self.phase = 'lobby'
        self.turn = None
        self.winner = None
        self.round = 1
        self.log = []
        self.votes = set()

    def join(self, identity, name):
        if len(self.players) >= 2 or self.phase != 'lobby' or identity in self.players:
            raise ValueError('Room is full. Wait for both players to leave.')
        if not isinstance(name, str) or not name.strip() or len(name) > 16:
            raise ValueError('Name must contain 1 to 16 characters.')
        if any(player.name == name for player in self.players.values()):
            raise ValueError('This name is already in use.')
        self.players[identity] = Player(name)
        if len(self.players) == 2:
            self.phase = 'placement'

    def ready(self, identity, fleet):
        player = self.players[identity]
        if self.phase != 'placement' or player.ready:
            raise ValueError('Fleet is already locked or placement is unavailable.')
        player.board = Board.from_fleet(fleet)
        if all(player.ready for player in self.players.values()):
            self.phase = 'battle'
            self.turn = list(self.players)[(self.round - 1) % 2]
            self.log = ['Battle started.']

    def attack(self, identity, x, y):
        if self.phase != 'battle' or self.turn != identity:
            raise ValueError('Wait for your turn.')
        enemy_id = self._opponent(identity)
        target = self.players[enemy_id].board
        result = target.receive_shot(x, y)
        name = self.players[identity].name
        self.log.append(f"{name}: {chr(65 + x)}{y + 1} — {result['kind']}")
        self.log = self.log[-4:]
        if target.statistics()['sunk'] == len(LENGTHS):
            self.phase, self.winner, self.turn = 'finished', identity, None
            self.players[identity].wins += 1
        else:
            self.turn = enemy_id
        return result

    def previous_targets(self, identity):
        enemy = self.players.get(self._opponent(identity))
        return enemy.board.targeted_cells if enemy and enemy.ready else set()

    def rematch(self, identity):
        if self.phase != 'finished':
            raise ValueError('Finish the current battle first.')
        self.votes.add(identity)
        if len(self.votes) == 2:
            for player in self.players.values():
                player.board = None
            self.round += 1
            self.phase, self.winner, self.turn = 'placement', None, None
            self.votes.clear()
            self.log = []

    def leave(self, identity):
        if identity in self.players:
            del self.players[identity]
            self.phase, self.turn = 'disconnected', None

    def view(self, identity):
        me = self.players[identity]
        enemy_id = self._opponent(identity)
        enemy = self.players.get(enemy_id)
        won = self.winner == identity
        return {
            'phase': self.phase,
            'round': self.round,
            'my_turn': self.turn == identity,
            'won': won,
            'me': me.summary(enemy, won),
            'enemy': enemy.summary(me, self.winner == enemy_id) if enemy else None,
            'fleet': me.board.fleet_records() if me.ready else [],
            'shots': enemy.board.shot_report() if enemy and enemy.ready else {},
            'incoming': me.board.shot_report() if me.ready else {},
            'log': self.log.copy(),
            'rematch_votes': len(self.votes),
            'voted_rematch': identity in self.votes,
        }

    def _opponent(self, identity):
        return next((other for other in self.players if other != identity), None)


class ComputerOpponent:
    def __init__(self, rng=None):
        self.rng = random if rng is None else rng

    def choose_target(self, tried):
        choices = []
        for y in range(SIZE):
            for x in range(SIZE):
                cell = (x, y)
                if cell not in tried:
                    choices.append(cell)
        return self.rng.choice(choices)


class LocalSession:
    def __init__(self, name, opponent=None, *, delay=0.55):
        self.match = Match()
        self.match.join('you', name)
        self.match.join('cpu', 'Computer' if name != 'Computer' else 'Practice opponent')
        self.match.ready('cpu', Board.random_fleet().fleet_records())
        self.opponent = ComputerOpponent() if opponent is None else opponent
        self.delay = delay
        self.error = ''
        self.fatal = False
        self.pending = set()
        self.due = None

    @property
    def state(self):
        return self.match.view('you')

    def ready(self, fleet):
        return self._apply(self.match.ready, 'you', fleet)

    def attack(self, x, y):
        return self._apply(self.match.attack, 'you', x, y)

    def rematch(self):
        if self._apply(self.match.rematch, 'you'):
            self.match.rematch('cpu')
            self.match.ready('cpu', Board.random_fleet().fleet_records())
            return True
        return False

    def _apply(self, action, *args):
        try:
            action(*args)
        except ValueError as error:
            self.error = str(error)
            return False
        self.error = ''
        return True

    def tick(self):
        if self.match.phase != 'battle' or self.match.turn != 'cpu':
            self.due = None
            return
        now = time.monotonic()
        if self.due is None:
            self.due = now + self.delay
        if now >= self.due:
            target = self.opponent.choose_target(self.match.previous_targets('cpu'))
            self.match.attack('cpu', *target)
            self.due = None

    def close(self):
        pass


MAX_MESSAGE = 65536


def send_message(stream, data):
    encoded = json.dumps(data, ensure_ascii=False).encode('utf-8') + b'\n'
    if len(encoded) > MAX_MESSAGE:
        raise ValueError('Message too large.')
    stream.write(encoded)
    stream.flush()


def receive_message(stream):
    line = stream.readline(MAX_MESSAGE + 1)
    if not line:
        raise ConnectionError('Connection closed.')
    if len(line) > MAX_MESSAGE or not line.endswith(b'\n'):
        raise ValueError('Invalid message length.')
    value = json.loads(line)
    if not isinstance(value, dict):
        raise ValueError('Expected a JSON object.')
    return value


class Connection:
    """Remote session. The game thread applies incoming snapshots in tick()."""

    def __init__(self, host, port, name):
        self.state = None
        self.error = ''
        self.fatal = False
        self.pending = set()
        self.commands = queue.Queue(maxsize=8)
        self.responses = queue.Queue()
        self.stop = threading.Event()
        self.socket = None
        self.thread = threading.Thread(target=self._run, args=(host, port, name), daemon=True)
        self.thread.start()

    def ready(self, fleet):
        return self._submit('ready', fleet=fleet)

    def attack(self, x, y):
        return self._submit('attack', x=x, y=y)

    def rematch(self):
        return self._submit('rematch')

    def _submit(self, action, **data):
        if self.fatal or self.pending:
            return False
        self.error = ''
        self.pending.add(action)
        self.commands.put_nowait({'action': action, **data})
        return True

    def tick(self):
        while True:
            try:
                action, response = self.responses.get_nowait()
            except queue.Empty:
                return
            self.pending.discard(action)
            if 'state' in response:
                self.state = response['state']
            if action != 'state' or response.get('error'):
                self.error = response.get('error', '')
            if response.get('fatal'):
                self.fatal = True
                self.pending.clear()

    def _run(self, host, port, name):
        try:
            with socket.create_connection((host, port), timeout=5) as sock:
                self.socket = sock
                with sock.makefile('rwb') as stream:
                    command = {'action': 'join', 'name': name}
                    while not self.stop.is_set():
                        send_message(stream, command)
                        response = receive_message(stream)
                        self.responses.put((command['action'], response))
                        if response.get('fatal'):
                            break
                        try:
                            command = self.commands.get(timeout=0.15)
                        except queue.Empty:
                            command = {'action': 'state'}
        except (OSError, ValueError) as error:
            if not self.stop.is_set():
                self.responses.put(('', {'error': f'Disconnected: {error}', 'fatal': True}))

    def close(self):
        self.stop.set()
        if self.socket:
            try:
                self.socket.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

def run(*, caption=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--connect', metavar='HOST')
    parser.add_argument('--port', type=int, default=65432)
    parser.add_argument('--name', default='Captain')
    parser.add_argument('--smoke', action='store_true', help='render one frame and exit')
    args = parser.parse_args()
    try:
        session = (Connection(args.connect, args.port, args.name)
                   if args.connect else LocalSession(args.name))
    except ValueError as error:
        parser.error(str(error))
    game = Game(session, board_type=Board, ship_type=Ship)
    if caption is not None:
        game.set_caption(caption)
    game.run(smoke=args.smoke)


if __name__ == '__main__':
    # EDIT C — Try your team name as the caption in both play modes.
    run(caption='Battleship Lab')
