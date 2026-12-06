"""Client connections

Learning goal
Trace how an outgoing command and an incoming reply cross the boundary between the game
and its connection.

Notation used below
- Parentheses call the named function, method or class with the values inside them.
- A dot looks up an attribute or method on the object to its left.
- In a call, name=value directs a value to that specific parameter.
- True and False are Boolean values, useful for flags such as ship orientation.
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import json
import queue
import socket
import threading

# from … import … brings selected names into this file so they can be used directly.
from .fleet import decode_fleet, encode_fleet

# The right side of = is evaluated first. The target on the left receives that value.
# A whole-number literal supplies an int, as used for cell counts and coordinates.
MAX_MESSAGE = 65536


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def send_message(stream, data):
    # + adds numbers or joins compatible sequences, depending on the operands.
    # A b prefix creates bytes. Network streams send and receive bytes.
    # Inside a literal, \n represents one newline character. It marks a line boundary.
    encoded = json.dumps(data, ensure_ascii=False).encode('utf-8') + b'\n'
    # if evaluates its condition and runs the indented block when the result is true.
    # < and > compare ordered values. Adding = includes the endpoint.
    if len(encoded) > MAX_MESSAGE:
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        raise ValueError('Message too large.')
    stream.write(encoded)
    stream.flush()


def receive_message(stream):
    line = stream.readline(MAX_MESSAGE + 1)
    # not reverses the truth value of the expression that follows.
    if not line:
        raise ConnectionError('Connection closed.')
    # or evaluates the right operand only if the left one is falsy.
    if len(line) > MAX_MESSAGE or not line.endswith(b'\n'):
        raise ValueError('Invalid message length.')
    value = json.loads(line)
    if not isinstance(value, dict):
        raise ValueError('Expected a JSON object.')
    # return immediately ends this call and hands the result back to its caller. A bare
    # return hands back None.
    return value


# class defines a new type. Indentation groups its methods and attributes.
class Connection:
    """Remote session. The game thread applies incoming snapshots in tick()."""

    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self, host, port, name):
        # None represents the absence of a value. It is distinct from zero or an empty
        # string.
        self.state = None
        self.error = ''
        self.fatal = False
        self.pending = set()
        self.commands = queue.Queue(maxsize=8)
        self.responses = queue.Queue()
        self.stop = threading.Event()
        self.socket = None
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        self.thread = threading.Thread(target=self._run, args=(host, port, name), daemon=True)
        self.thread.start()

    def ready(self, fleet):
        return self._submit('ready', fleet=encode_fleet(fleet))

    def attack(self, x, y):
        return self._submit('attack', x=x, y=y)

    def rematch(self):
        return self._submit('rematch')

    # In a definition **name collects extra named arguments in a dictionary.
    def _submit(self, action, **data):
        if self.fatal or self.pending:
            return False
        self.error = ''
        self.pending.add(action)
        # A dictionary pairs keys with values. The colon separates each key from its value.
        # Inside a dictionary, **mapping copies its entries into the new dictionary. Later
        # values win if keys repeat.
        self.commands.put_nowait({'action': action, **data})
        return True

    def tick(self):
        # while checks its condition before each iteration and repeats while it remains true.
        while True:
            # try encloses work that may raise. If an exception occurs, execution jumps to a
            # matching handler.
            try:
                # Comma-separated targets unpack values in order. Match each target to the
                # value in the same position.
                action, response = self.responses.get_nowait()
            # except handles the listed exception types. An as name, when present, refers to
            # the caught exception.
            except queue.Empty:
                return
            self.pending.discard(action)
            # in tests membership in a collection. In a dictionary it checks the keys.
            if 'state' in response:
                # value[key] reads or updates one entry. A sequence uses an index starting at
                # zero; a dictionary uses a key.
                self.state = response['state']
            # != is true when the two values differ.
            if action != 'state' or response.get('error'):
                self.error = response.get('error', '')
            if response.get('fatal'):
                self.fatal = True
                self.pending.clear()

    def _run(self, host, port, name):
        try:
            # with enters a context and exits it at the end of the block, including when an
            # exception occurs.
            # as binds the value supplied on entry to a local name for use in the block.
            with socket.create_connection((host, port), timeout=5) as sock:
                self.socket = sock
                with sock.makefile('rwb') as stream:
                    command = {'action': 'join', 'name': name}
                    while not self.stop.is_set():
                        send_message(stream, command)
                        response = receive_message(stream)
                        if 'state' in response:
                            state = response['state']
                            state['fleet'] = decode_fleet(state['fleet'], ship_types=self.ship_types)
                        self.responses.put((command['action'], response))
                        if response.get('fatal'):
                            # break leaves the nearest enclosing loop immediately.
                            break
                        try:
                            # A decimal-point literal represents a floating-point number.
                            command = self.commands.get(timeout=0.15)
                        except queue.Empty:
                            command = {'action': 'state'}
        except (OSError, ValueError) as error:
            if not self.stop.is_set():
                # An f-string evaluates the expressions in braces and inserts their values
                # into the text.
                self.responses.put(('', {'error': f'Disconnected: {error}', 'fatal': True}))

    def close(self):
        self.stop.set()
        if self.socket:
            try:
                self.socket.shutdown(socket.SHUT_RDWR)
            except OSError:
                # pass is an empty statement. It satisfies the requirement for a block
                # without performing an action.
                pass
