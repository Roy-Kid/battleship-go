"""Add a computer opponent to the shared Match rules."""
import argparse
from teaching.game import Game
from teaching.session import LocalSession
from teaching.opponent import ComputerOpponent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--name', default='Captain')
    parser.add_argument('--smoke', action='store_true')
    args = parser.parse_args()

    opponent = ComputerOpponent()
    # EDIT C — Try a 1.2-second pause so you can see the turn change.
    session = LocalSession(args.name, opponent, delay=0.55)
    Game(session).run(smoke=args.smoke)


if __name__ == '__main__':
    main()
