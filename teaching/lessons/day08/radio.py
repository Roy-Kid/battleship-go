"""Lesson 8 · Relay a shot to a partner

Learning goal
A Shot carries a sender and a target. JSON text can travel to another process, which
rebuilds the data.

Predict before running
Follow (3, 4) from Python values into a message and back. Where is the value text, and
where is it a number?

Notation used below
- class defines a new type. Indentation groups its methods and attributes.
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import argparse
import socketserver
import threading


# from … import … brings selected names into this file so they can be used directly.
from teaching.network import receive_message, send_message


# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
# A dot looks up an attribute or method on the object to its left.
class RadioRoom(socketserver.ThreadingTCPServer):
    # The right side of = is evaluated first. The target on the left receives that value.
    # True and False are Boolean values, useful for flags such as ship orientation.
    allow_reuse_address = True
    daemon_threads = True

    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self, address):
        # Parentheses call the named function, method or class with the values inside them.
        # super() finds inherited behavior; calling its method uses the current instance.
        super().__init__(address, RadioHandler)
        self.members = set()
        self.lock = threading.Lock()

    def relay(self, command, sender):
        # with enters a context and exits it at the end of the block, including when an
        # exception occurs.
        with self.lock:
            # for takes one item at a time from the iterable and runs the body for that item.
            for receiver in list(self.members):
                # A dictionary pairs keys with values. The colon separates each key from its
                # value.
                # Inside a dictionary, **mapping copies its entries into the new dictionary.
                # Later values win if keys repeat.
                # A if condition else B is an expression: it evaluates just the chosen branch
                # and supplies that value.
                # is checks whether the two references point to the very same object.
                message = {'kind': 'ack' if receiver is sender else 'signal', **command}
                # try encloses work that may raise. If an exception occurs, execution jumps
                # to a matching handler.
                try:
                    send_message(receiver, message)
                # except handles the listed exception types. An as name, when present, refers
                # to the caught exception.
                except OSError:
                    self.members.discard(receiver)


class RadioHandler(socketserver.StreamRequestHandler):
    def handle(self):
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        self.request.settimeout(300)
        with self.server.lock:
            self.server.members.add(self.wfile)
        try:
            # while checks its condition before each iteration and repeats while it remains
            # true.
            while True:
                command = receive_message(self.rfile)
                # Comma-separated targets unpack values in order. Match each target to the
                # value in the same position.
                # A tuple keeps values in a fixed order. The comma groups the entries, for
                # example a column and row.
                name, x, y = command.get('name'), command.get('x'), command.get('y')
                # if evaluates its condition and runs the indented block when the result is
                # true.
                # or evaluates the right operand only if the left one is falsy.
                # != is true when the two values differ.
                # not reverses the truth value of the expression that follows.
                # is not checks that two references point to different objects.
                # and evaluates the right operand only if the left one is truthy.
                # Chained comparisons require each neighboring comparison to be true.
                # < and > compare ordered values. Adding = includes the endpoint.
                if (command.get('action') != 'attack' or not isinstance(name, str)
                        or type(x) is not int or type(y) is not int
                        or not (0 <= x < 10 and 0 <= y < 10)):
                    with self.server.lock:
                        send_message(self.wfile, {'kind': 'error', 'message': 'Send a name and a cell from 0 to 9.'})
                    # continue skips the remaining work in this iteration and starts the next
                    # one.
                    continue
                # value[key] reads or updates one entry. A sequence uses an index starting at
                # zero; a dictionary uses a key.
                # A colon inside brackets selects a slice. Its stop position is excluded.
                self.server.relay({'name': name[:16], 'action': 'attack', 'x': x, 'y': y}, self.wfile)
        except (OSError, ValueError):
            # pass is an empty statement. It satisfies the requirement for a block without
            # performing an action.
            pass
        # finally runs during cleanup whether the protected work succeeded or raised an
        # exception.
        finally:
            with self.server.lock:
                self.server.members.discard(self.wfile)


def main():
    # In a call, name=value directs a value to that specific parameter.
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65433)
    args = parser.parse_args()
    # as binds the value supplied on entry to a local name for use in the block.
    with RadioRoom((args.host, args.port)) as server:
        host, port = server.server_address
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        print(f'Radio room at {host}:{port}', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
