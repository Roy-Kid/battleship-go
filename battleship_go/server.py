"""No graphics dependency. LAN: python -m battleship_go.server --host 0.0.0.0"""
import argparse

from battleship_runtime.server import GameServer as RoomServer
from battleship_go.match import Match
from battleship_go.ship import FLEET


class GameServer(RoomServer):
    match_type = Match
    ship_types = FLEET


def main():
    parser = argparse.ArgumentParser(description='Battleship Go server')
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65432)
    parser.add_argument('--headless', action='store_true')
    args = parser.parse_args()
    address = (args.host, args.port)
    if args.headless:
        with GameServer(address) as server:
            host, port = server.server_address
            print(f'Server listening on {host}:{port}. Ctrl+C to stop.', flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
    else:
        from battleship_go.server_window import GameServerWindow

        GameServerWindow(address, GameServer).run()


if __name__ == '__main__':
    main()
