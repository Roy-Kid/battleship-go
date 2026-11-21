"""Battleship Lab. Play the computer, or use --connect HOST --name Alice."""
import argparse
# Allow both the file path and the package entry point.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from teaching.refactored.game import Game
from teaching.refactored.network import Connection
from teaching.refactored.session import LocalSession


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
    game = Game(session)
    if caption is not None:
        game.set_caption(caption)
    game.run(smoke=args.smoke)


if __name__ == '__main__':
    run()
