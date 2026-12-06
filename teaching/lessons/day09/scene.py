"""Lesson 9 · Send an entire legal sequence through either implementation

Learning goal
A captain uses a session to give orders. Local and remote sessions accept the same
commands, but a remote reply takes time.

Predict before running
Before attacking, find the state that proves it is this captain's turn. When is a shot
result available?

Notation used below
- Parentheses call the named function, method or class with the values inside them.
- A dot looks up an attribute or method on the object to its left.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board
from teaching.network import Connection
from teaching.session import LocalSession


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def configure(parser):
    # Quotes delimit text. Python treats the characters between them as a string value.
    # In a call, name=value directs a value to that specific parameter.
    parser.add_argument('--connect', metavar='HOST')
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    parser.add_argument('--port', type=int, default=65432)
    parser.add_argument('--name', default='Captain')


def show(captain_type, args):
    # The right side of = is evaluated first. The target on the left receives that value.
    # A if condition else B is an expression: it evaluates just the chosen branch and
    # supplies that value.
    session = (Connection(args.connect, args.port, args.name)
               if args.connect else LocalSession(args.name))
    # try encloses work that may raise. If an exception occurs, execution jumps to a matching
    # handler.
    try:
        # True and False are Boolean values, useful for flags such as ship orientation.
        print('Waiting for placement…', flush=True)
        captain = captain_type(session)
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        report = captain.deploy_and_fire(Board.random_fleet().ships, (3, 4))
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        print(f'Target (3, 4): {report["kind"]}', flush=True)
        # if evaluates its condition and runs the indented block when the result is true.
        if args.connect:
            # Stay connected until the second player has fired, too.
            # lambda builds a small function from one expression. Everything after its colon
            # is the result of a later call.
            captain.wait_for(lambda state: bool(state['incoming']))
    # except handles the listed exception types. An as name, when present, refers to the
    # caught exception.
    except RuntimeError as error:
        print(error)
    # finally runs during cleanup whether the protected work succeeded or raised an
    # exception.
    finally:
        session.close()
