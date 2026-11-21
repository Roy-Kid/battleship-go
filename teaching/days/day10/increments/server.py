"""Start the shared Battleship server for this lesson."""

# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

import random
import json
import threading
import argparse
import socketserver
import uuid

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



class GameServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

    def __init__(self, address):
        super().__init__(address, Handler)
        self.match = Match()
        self.lock = threading.Lock()


class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        identity = uuid.uuid4().hex
        joined = False
        self.request.settimeout(30)
        try:
            request = receive_message(self.rfile)
            with self.server.lock:
                try:
                    if request.get('action') != 'join':
                        raise ValueError('Join the room first.')
                    self.server.match.join(identity, request.get('name'))
                    joined = True
                    response = {'state': self.server.match.view(identity)}
                except ValueError as error:
                    response = {'error': str(error), 'fatal': True}
            send_message(self.wfile, response)
            if not joined:
                return
            while True:
                request = receive_message(self.rfile)
                with self.server.lock:
                    match = self.server.match
                    error = ''
                    try:
                        action = request.get('action')
                        if action == 'ready':
                            match.ready(identity, request.get('fleet'))
                        elif action == 'attack':
                            match.attack(identity, request.get('x'), request.get('y'))
                        elif action == 'rematch':
                            match.rematch(identity)
                        elif action != 'state':
                            raise ValueError('Unknown action.')
                    except ValueError as exc:
                        error = str(exc)
                    response = {'state': match.view(identity), 'error': error}
                send_message(self.wfile, response)
        except (OSError, ValueError, ConnectionError):
            pass  # Connection ended; finally notifies the other player.
        finally:
            if joined:
                with self.server.lock:
                    self.server.match.leave(identity)
                    if not self.server.match.players:
                        self.server.match = Match()


def run():
    parser = argparse.ArgumentParser(description='Battleship classroom server')
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65432)
    args = parser.parse_args()
    with GameServer((args.host, args.port)) as server:
        host, port = server.server_address
        print(f'Server listening on {host}:{port}. Ctrl+C to stop.', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    run()
