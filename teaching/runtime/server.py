"""The classroom game server

Learning goal
Follow a client command to the server that owns the match. Find where the room selects
the rules for this game.

Notation used below
- class defines a new type. Indentation groups its methods and attributes.
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import socket
import socketserver
import threading
import uuid
# from … import … brings selected names into this file so they can be used directly.
from .fleet import decode_fleet, encode_fleet
from .network import send_message, receive_message


# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
# A dot looks up an attribute or method on the object to its left.
class GameServer(socketserver.ThreadingTCPServer):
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
        super().__init__(address, Handler)
        self.match = self.match_type()
        self.lock = threading.Lock()
        self._sockets = set()
        self._closing = False

    def process_request(self, request, client_address):
        # with enters a context and exits it at the end of the block, including when an
        # exception occurs.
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
            # for takes one item at a time from the iterable and runs the body for that item.
            for connection in self._sockets:
                # try encloses work that may raise. If an exception occurs, execution jumps
                # to a matching handler.
                try:
                    connection.shutdown(socket.SHUT_RDWR)
                # except handles the listed exception types. An as name, when present, refers
                # to the caught exception.
                except OSError:
                    # pass is an empty statement. It satisfies the requirement for a block
                    # without performing an action.
                    pass

    # @property lets callers read a calculated value using attribute syntax, without
    # parentheses.
    @property
    def player_names(self):
        with self.lock:
            # return immediately ends this call and hands the result back to its caller. A
            # bare return hands back None.
            return self.match.names


class Handler(socketserver.StreamRequestHandler):
    def snapshot(self, identity):
        state = self.server.match.view(identity)
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        # Quotes delimit text. Python treats the characters between them as a string value.
        state['fleet'] = encode_fleet(state['fleet'])
        return state

    def handle(self):
        identity = uuid.uuid4().hex
        joined = False
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        self.request.settimeout(30)
        try:
            request = receive_message(self.rfile)
            with self.server.lock:
                try:
                    # if evaluates its condition and runs the indented block when the result
                    # is true.
                    # or evaluates the right operand only if the left one is falsy.
                    # != is true when the two values differ.
                    if self.server._closing or request.get('action') != 'join':
                        # raise interrupts normal execution with an exception. A matching
                        # except block can handle it.
                        raise ValueError('Join the room first.')
                    self.server.match.join(identity, request.get('name'))
                    joined = True
                    # A dictionary pairs keys with values. The colon separates each key from
                    # its value.
                    response = {'state': self.snapshot(identity)}
                except ValueError as error:
                    response = {'error': str(error), 'fatal': True}
            send_message(self.wfile, response)
            # not reverses the truth value of the expression that follows.
            if not joined:
                return
            # while checks its condition before each iteration and repeats while it remains
            # true.
            while True:
                request = receive_message(self.rfile)
                with self.server.lock:
                    match = self.server.match
                    error = ''
                    try:
                        action = request.get('action')
                        # == compares values and gives a Boolean result.
                        if action == 'ready':
                            # In a call, name=value directs a value to that specific
                            # parameter.
                            match.ready(identity, decode_fleet(request.get('fleet'), ship_types=self.server.ship_types))
                        # elif tests the next condition only when the earlier branch did not
                        # match.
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
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        except (OSError, ValueError, ConnectionError):
            pass  # Connection ended; finally notifies the other player.
        # finally runs during cleanup whether the protected work succeeded or raised an
        # exception.
        finally:
            if joined:
                with self.server.lock:
                    self.server.match.leave(identity)
                    if not self.server.match.names:
                        self.server.match = self.server.match_type()
