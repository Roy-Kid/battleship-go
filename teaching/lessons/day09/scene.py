"""Send an entire legal sequence through either implementation."""

from teaching.board import Board
from teaching.network import Connection
from teaching.session import LocalSession


def configure(parser):
    parser.add_argument('--connect', metavar='HOST')
    parser.add_argument('--port', type=int, default=65432)
    parser.add_argument('--name', default='Captain')


def show(captain_type, args):
    session = (Connection(args.connect, args.port, args.name)
               if args.connect else LocalSession(args.name))
    try:
        print('Waiting for placement…', flush=True)
        captain = captain_type(session)
        report = captain.deploy_and_fire(Board.random_fleet().ships, (3, 4))
        print(f'Target (3, 4): {report["kind"]}', flush=True)
        if args.connect:
            # Stay connected until the second player has fired, too.
            captain.wait_for(lambda state: bool(state['incoming']))
    except RuntimeError as error:
        print(error)
    finally:
        session.close()
