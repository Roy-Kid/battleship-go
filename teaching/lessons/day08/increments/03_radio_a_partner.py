"""Exchange JSON shot coordinates with a classroom partner."""
import argparse


import socket
import threading

from teaching.network import send_message, receive_message


class Radio:
    def __init__(self, host, port):
        self.socket = socket.create_connection((host, port), timeout=5)
        self.socket.settimeout(None)
        self.stream = self.socket.makefile('rwb')

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        try:
            self.socket.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        self.stream.close()
        self.socket.close()

    def send(self, data):
        send_message(self.stream, data)

    def listen(self, handle_message):
        def read():
            try:
                while True:
                    handle_message(receive_message(self.stream))
            except (OSError, ValueError):
                pass

        threading.Thread(target=read, daemon=True).start()

    def reply(self):
        return receive_message(self.stream)

def shot(name, x, y):
    # READ C — This dictionary is sent as JSON by radio.send().
    return {'action': 'attack', 'name': name, 'x': x, 'y': y}


def show(message):
    if message['kind'] == 'error':
        print(f"Radio error: {message['message']}", flush=True)
    else:
        print(f"\n{message['kind'].upper()} {message['name']}: {(message['x'], message['y'])}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65433)
    parser.add_argument('--name', default='Scout')
    parser.add_argument('--once', nargs=2, type=int, metavar=('X', 'Y'))
    args = parser.parse_args()
    try:
        with Radio(args.host, args.port) as radio:
            if args.once is not None:
                radio.send(shot(args.name, *args.once))
                while True:
                    reply = radio.reply()
                    if reply['kind'] in ('ack', 'error'):
                        show(reply)
                        return
            radio.listen(show)
            print('Type two coordinates like 4 1, or q to quit.')
            # EDIT C — Change the opening coordinates from 4, 1 to 6, 2.
            radio.send(shot(args.name, 4, 1))
            while True:
                line = input('Radio> ').strip()
                if line.lower() == 'q':
                    break
                try:
                    x, y = map(int, line.split())
                except ValueError:
                    print('Type exactly two whole numbers, separated by a space.')
                else:
                    radio.send(shot(args.name, x, y))
    except (EOFError, KeyboardInterrupt):
        pass
    except OSError as error:
        parser.exit(1, f'Radio unavailable: {error}\n')


if __name__ == '__main__':
    main()
