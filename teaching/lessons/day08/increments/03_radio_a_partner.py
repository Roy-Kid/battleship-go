"""Lesson 8 · Exchange JSON shot coordinates with a classroom partner

Learning goal
A Shot carries a sender and a target. JSON text can travel to another process, which
rebuilds the data.

Predict before running
Follow (3, 4) from Python values into a message and back. Where is the value text, and
where is it a number?

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- The right side of = is evaluated first. The target on the left receives that value.
- A dot looks up an attribute or method on the object to its left.
- Parentheses call the named function, method or class with the values inside them.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import argparse


import socket
import threading

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day08.solution import Shot
from teaching.network import receive_message, send_message


# class defines a new type. Indentation groups its methods and attributes.
class Radio:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self, host, port):
        # In a call, name=value directs a value to that specific parameter.
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        self.socket = socket.create_connection((host, port), timeout=5)
        # None represents the absence of a value. It is distinct from zero or an empty
        # string.
        self.socket.settimeout(None)
        # Quotes delimit text. Python treats the characters between them as a string value.
        self.stream = self.socket.makefile('rwb')

    # __enter__ supplies the value used by with. __exit__ releases resources when leaving the
    # block.
    def __enter__(self):
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        return self

    # A starred parameter collects extra positional arguments into a tuple.
    def __exit__(self, *exc):
        # try encloses work that may raise. If an exception occurs, execution jumps to a
        # matching handler.
        try:
            self.socket.shutdown(socket.SHUT_RDWR)
        # except handles the listed exception types. An as name, when present, refers to the
        # caught exception.
        except OSError:
            # pass is an empty statement. It satisfies the requirement for a block without
            # performing an action.
            pass
        self.stream.close()
        self.socket.close()

    def send(self, shot):
        send_message(self.stream, shot.message())

    def listen(self, handle_message):
        # This inner function can read names in its enclosing function even when called later
        # as a callback.
        def read():
            try:
                # while checks its condition before each iteration and repeats while it
                # remains true.
                # True and False are Boolean values, useful for flags such as ship
                # orientation.
                while True:
                    handle_message(receive_message(self.stream))
            except (OSError, ValueError):
                pass

        threading.Thread(target=read, daemon=True).start()

    def reply(self):
        return receive_message(self.stream)


def show(message):
    # if evaluates its condition and runs the indented block when the result is true.
    # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
    # dictionary uses a key.
    # == compares values and gives a Boolean result.
    if message['kind'] == 'error':
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        print(f"Radio error: {message['message']}", flush=True)
    # else runs the alternative block when the previous conditions did not match.
    else:
        # Inside a literal, \n represents one newline character. It marks a line boundary.
        print(f"\n{message['kind'].upper()} {message['name']}: {(message['x'], message['y'])}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65433)
    parser.add_argument('--name', default='Scout')
    parser.add_argument('--once', nargs=2, type=int, metavar=('X', 'Y'))
    args = parser.parse_args()
    try:
        # with enters a context and exits it at the end of the block, including when an
        # exception occurs.
        # as binds the value supplied on entry to a local name for use in the block.
        with Radio(args.host, args.port) as radio:
            # is not checks that two references point to different objects.
            if args.once is not None:
                # * in a call unpacks an iterable into separate positional arguments, in
                # order.
                radio.send(Shot(args.name, *args.once))
                while True:
                    reply = radio.reply()
                    # in tests membership in a collection. In a dictionary it checks the
                    # keys.
                    if reply['kind'] in ('ack', 'error'):
                        show(reply)
                        return
            # Passing the callable by name hands over behavior to run later. Adding () here
            # would call it immediately.
            radio.listen(show)
            print('Type two coordinates like 4 1, or q to quit.')
            # EDIT C — Change the opening coordinates from 4, 1 to 6, 2.
            radio.send(Shot(args.name, 4, 1))
            while True:
                line = input('Radio> ').strip()
                if line.lower() == 'q':
                    # break leaves the nearest enclosing loop immediately.
                    break
                try:
                    # Comma-separated targets unpack values in order. Match each target to
                    # the value in the same position.
                    x, y = map(int, line.split())
                except ValueError:
                    print('Type exactly two whole numbers, separated by a space.')
                else:
                    radio.send(Shot(args.name, x, y))
    except (EOFError, KeyboardInterrupt):
        pass
    except OSError as error:
        parser.exit(1, f'Radio unavailable: {error}\n')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
