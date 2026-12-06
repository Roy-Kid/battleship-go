"""No graphics dependency. LAN: python -m teaching.server --host 0.0.0.0"""
import argparse

from teaching.match import Match
from teaching.runtime.server import GameServer as RoomServer
from teaching.ship import FLEET


class GameServer(RoomServer):
    match_type = Match
    ship_types = FLEET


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
