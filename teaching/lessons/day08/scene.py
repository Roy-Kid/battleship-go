"""Lesson 8 · Run a terminal round trip locally or with another radio participant

Learning goal
A Shot carries a sender and a target. JSON text can travel to another process, which
rebuilds the data.

Predict before running
Follow (3, 4) from Python values into a message and back. Where is the value text, and
where is it a number?

Notation used below
- Parentheses call the named function, method or class with the values inside them.
- A dot looks up an attribute or method on the object to its left.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import json
import socket

# from … import … brings selected names into this file so they can be used directly.
from teaching.network import receive_message


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def configure(parser):
    # Quotes delimit text. Python treats the characters between them as a string value.
    # In a call, name=value directs a value to that specific parameter.
    parser.add_argument('--connect', metavar='HOST')
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    parser.add_argument('--port', type=int, default=65433)
    parser.add_argument('--name', default='Captain')
    parser.add_argument('--listen', action='store_true', help='receive another captain’s next shot')


def show(shot_type, args):
    # The right side of = is evaluated first. The target on the left receives that value.
    signal = shot_type(args.name, 3, 4).to_json()
    shot = shot_type.from_json(signal)
    print(signal)
    # An f-string evaluates the expressions in braces and inserts their values into the text.
    # A tuple keeps values in a fixed order. The comma groups the entries, for example a
    # column and row.
    print(f'Coordinates: {(shot.x, shot.y)}')
    # if evaluates its condition and runs the indented block when the result is true.
    if args.connect:
        # with enters a context and exits it at the end of the block, including when an
        # exception occurs.
        # as binds the value supplied on entry to a local name for use in the block.
        with socket.create_connection((args.connect, args.port), timeout=30) as sock:
            with sock.makefile('rb') as stream:
                if args.listen:
                    # True and False are Boolean values, useful for flags such as ship
                    # orientation.
                    print('Listening for one shot…', flush=True)
                # else runs the alternative block when the previous conditions did not match.
                else:
                    # + adds numbers or joins compatible sequences, depending on the
                    # operands.
                    # Inside a literal, \n represents one newline character. It marks a line
                    # boundary.
                    sock.sendall((signal + '\n').encode('utf-8'))
                response = receive_message(stream)
                # value[key] reads or updates one entry. A sequence uses an index starting at
                # zero; a dictionary uses a key.
                # == compares values and gives a Boolean result.
                if response['kind'] == 'error':
                    print(response['message'])
                else:
                    reply = shot_type.from_json(json.dumps(response))
                    print(f'{response["kind"]} from {response["name"]}: '
                          f'{(reply.x, reply.y)}')
