"""Talk to the classroom server using the same operations."""
import argparse


# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

import random
import json
import queue
import socket
import threading
import time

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


def training_fleet(scout_cell=(4, 4)):
    board = Board()
    board.place(Ship('Carrier', 0, 0))
    board.place(Ship('Cruiser', 0, 2))
    board.place(Ship('Scout', *scout_cell))
    return board.fleet_records()


def ready_fleet(session):
    return session.ready(training_fleet())


def fire(session, x, y):
    return session.attack(x, y)


def wait_for(session, condition, seconds=30):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        session.tick()
        if session.error:
            raise ValueError(session.error)
        if session.state and session.state['phase'] == 'disconnected':
            raise ValueError('Your partner disconnected.')
        if session.state and not session.pending and condition(session.state):
            return session.state
        time.sleep(0.05)
    raise TimeoutError('Timed out. Check that both partners joined and are ready.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--name', required=True)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65432)
    args = parser.parse_args()
    session = Connection(args.host, args.port, args.name)
    try:
        wait_for(session, lambda state: state['phase'] == 'placement')
        ready_fleet(session)
        print('Fleet sent. Waiting for my turn...', flush=True)
        wait_for(session, lambda state: state['my_turn'])
        # EDIT B — Replace (0, 0) with (9, 9). Both partners use the same fleet.
        target = (0, 0)
        fire(session, *target)
        state = wait_for(session, lambda state: bool(state['shots']))
        print('Remote session')
        print('Target:', target, 'Report:', state['shots'])
        input('Wait for your partner to finish. Press Enter to leave. ')
    except (ValueError, TimeoutError) as error:
        parser.exit(1, f'{error}\n')
    except (EOFError, KeyboardInterrupt):
        pass
    finally:
        session.close()


if __name__ == '__main__':
    main()
