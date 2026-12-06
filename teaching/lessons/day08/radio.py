"""Teacher-supplied radio room. For LAN use, add --host 0.0.0.0."""
import argparse
import socketserver
import threading


from teaching.network import receive_message, send_message


class RadioRoom(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

    def __init__(self, address):
        super().__init__(address, RadioHandler)
        self.members = set()
        self.lock = threading.Lock()

    def relay(self, command, sender):
        with self.lock:
            for receiver in list(self.members):
                message = {'kind': 'ack' if receiver is sender else 'signal', **command}
                try:
                    send_message(receiver, message)
                except OSError:
                    self.members.discard(receiver)


class RadioHandler(socketserver.StreamRequestHandler):
    def handle(self):
        self.request.settimeout(300)
        with self.server.lock:
            self.server.members.add(self.wfile)
        try:
            while True:
                command = receive_message(self.rfile)
                name, x, y = command.get('name'), command.get('x'), command.get('y')
                if (command.get('action') != 'attack' or not isinstance(name, str)
                        or type(x) is not int or type(y) is not int
                        or not (0 <= x < 10 and 0 <= y < 10)):
                    with self.server.lock:
                        send_message(self.wfile, {'kind': 'error', 'message': 'Send a name and a cell from 0 to 9.'})
                    continue
                self.server.relay({'name': name[:16], 'action': 'attack', 'x': x, 'y': y}, self.wfile)
        except (OSError, ValueError):
            pass
        finally:
            with self.server.lock:
                self.server.members.discard(self.wfile)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65433)
    args = parser.parse_args()
    with RadioRoom((args.host, args.port)) as server:
        host, port = server.server_address
        print(f'Radio room at {host}:{port}', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
