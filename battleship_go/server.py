"""No graphics dependency. LAN: python -m battleship_go.server --host 0.0.0.0"""
import argparse
import socket
import socketserver
import threading
import uuid
from battleship_go.fleet_records import decode_fleet, encode_fleet
from battleship_go.match import Match
from battleship_go.network import send_message, receive_message


class GameServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

    def __init__(self, address):
        super().__init__(address, Handler)
        self.match = Match()
        self.lock = threading.Lock()
        self._sockets = set()
        self._closing = False

    def process_request(self, request, client_address):
        with self.lock:
            self._sockets.add(request)
        super().process_request(request, client_address)

    def shutdown_request(self, request):
        with self.lock:
            self._sockets.discard(request)
        super().shutdown_request(request)

    def server_close(self):
        super().server_close()
        with self.lock:
            self._closing = True
            for connection in self._sockets:
                try:
                    connection.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass

    @property
    def player_names(self):
        with self.lock:
            return self.match.names


class Handler(socketserver.StreamRequestHandler):
    def snapshot(self, identity):
        state = self.server.match.view(identity)
        state['fleet'] = encode_fleet(state['fleet'])
        return state

    def handle(self):
        identity = uuid.uuid4().hex
        joined = False
        self.request.settimeout(30)
        try:
            request = receive_message(self.rfile)
            with self.server.lock:
                try:
                    if self.server._closing or request.get('action') != 'join':
                        raise ValueError('Join the room first.')
                    self.server.match.join(identity, request.get('name'))
                    joined = True
                    response = {'state': self.snapshot(identity)}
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
                            match.ready(identity, decode_fleet(request.get('fleet')))
                        elif action == 'attack':
                            match.attack(identity, request.get('x'), request.get('y'))
                        elif action == 'rematch':
                            match.rematch(identity)
                        elif action != 'state':
                            raise ValueError('Unknown action.')
                    except ValueError as exc:
                        error = str(exc)
                    response = {'state': self.snapshot(identity), 'error': error}
                send_message(self.wfile, response)
        except (OSError, ValueError, ConnectionError):
            pass  # Connection ended; finally notifies the other player.
        finally:
            if joined:
                with self.server.lock:
                    self.server.match.leave(identity)
                    if not self.server.match.names:
                        self.server.match = Match()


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
