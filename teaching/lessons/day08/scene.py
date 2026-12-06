"""Run a terminal round trip locally or with another radio participant."""
import json
import socket

from teaching.network import receive_message


def configure(parser):
    parser.add_argument('--connect', metavar='HOST')
    parser.add_argument('--port', type=int, default=65433)
    parser.add_argument('--name', default='Captain')
    parser.add_argument('--listen', action='store_true', help='receive another captain’s next shot')


def show(shot_type, args):
    signal = shot_type(args.name, 3, 4).to_json()
    shot = shot_type.from_json(signal)
    print(signal)
    print(f'Coordinates: {(shot.x, shot.y)}')
    if args.connect:
        with socket.create_connection((args.connect, args.port), timeout=30) as sock:
            with sock.makefile('rb') as stream:
                if args.listen:
                    print('Listening for one shot…', flush=True)
                else:
                    sock.sendall((signal + '\n').encode('utf-8'))
                response = receive_message(stream)
                if response['kind'] == 'error':
                    print(response['message'])
                else:
                    reply = shot_type.from_json(json.dumps(response))
                    print(f'{response["kind"]} from {response["name"]}: '
                          f'{(reply.x, reply.y)}')
