"""The classroom game server

Learning goal
Follow a client command to the server that owns the match. Find where the room selects
the rules for this game.

Notation used below
- Parentheses call the named function, method or class with the values inside them.
- A dot looks up an attribute or method on the object to its left.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import argparse

# from … import … brings selected names into this file so they can be used directly.
from teaching.match import Match
# as gives an imported name a local spelling. Both names refer to the same object.
from teaching.runtime.server import GameServer as RoomServer
from teaching.ship import FLEET


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class GameServer(RoomServer):
    # The right side of = is evaluated first. The target on the left receives that value.
    match_type = Match
    ship_types = FLEET


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def run():
    # In a call, name=value directs a value to that specific parameter.
    # Quotes delimit text. Python treats the characters between them as a string value.
    parser = argparse.ArgumentParser(description='Battleship classroom server')
    parser.add_argument('--host', default='127.0.0.1')
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    parser.add_argument('--port', type=int, default=65432)
    args = parser.parse_args()
    # with enters a context and exits it at the end of the block, including when an exception
    # occurs.
    # as binds the value supplied on entry to a local name for use in the block.
    with GameServer((args.host, args.port)) as server:
        # Comma-separated targets unpack values in order. Match each target to the value in
        # the same position.
        host, port = server.server_address
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # True and False are Boolean values, useful for flags such as ship orientation.
        print(f'Server listening on {host}:{port}. Ctrl+C to stop.', flush=True)
        # try encloses work that may raise. If an exception occurs, execution jumps to a
        # matching handler.
        try:
            server.serve_forever()
        # except handles the listed exception types. An as name, when present, refers to the
        # caught exception.
        except KeyboardInterrupt:
            # pass is an empty statement. It satisfies the requirement for a block without
            # performing an action.
            pass


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    run()
