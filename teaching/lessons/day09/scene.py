"""Send an entire legal sequence through either implementation."""
import time

from teaching.board import Board
from teaching.network import Connection
from teaching.session import LocalSession


def configure(parser):
    parser.add_argument('--connect', metavar='HOST')
    parser.add_argument('--port', type=int, default=65432)
    parser.add_argument('--name', default='Captain')


def wait_for(session, condition, seconds=60):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        session.tick()
        if session.state and condition(session.state):
            return session.state
        if session.fatal or session.error or (session.state and session.state['phase'] == 'disconnected'):
            raise RuntimeError(session.error or 'The other captain disconnected.')
        time.sleep(0.05)
    raise RuntimeError('Timed out waiting for the other captain.')


def show(work, args):
    lock_fleet, fire = work
    session = (Connection(args.connect, args.port, args.name)
               if args.connect else LocalSession(args.name))
    try:
        print('Waiting for placement…', flush=True)
        wait_for(session, lambda state: state['phase'] == 'placement')
        if not lock_fleet(session, Board.random_fleet().ships):
            print('The fleet was not submitted.')
            return
        print('Fleet submitted. Waiting for your turn…', flush=True)
        wait_for(session, lambda state: state['my_turn'])
        if not fire(session, 3, 4):
            print('The shot was not submitted.')
            return
        state = wait_for(session, lambda state: bool(state['shots']))
        print(f'Target (3, 4): {state["shots"][0][2]["kind"]}', flush=True)
        if args.connect:
            # Stay connected until the second player has fired, too.
            wait_for(session, lambda state: bool(state['incoming']))
    except RuntimeError as error:
        print(error)
    finally:
        session.close()
