"""Lesson 9 · Talk to the classroom server using the same operations

Learning goal
A captain uses a session to give orders. Local and remote sessions accept the same
commands, but a remote reply takes time.

Predict before running
Before attacking, find the state that proves it is this captain's turn. When is a shot
result available?

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- Parentheses call the named function, method or class with the values inside them.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import argparse
# from … import … brings selected names into this file so they can be used directly.
from teaching.network import Connection
from teaching.lessons.day06.practice import training_fleet
from teaching.lessons.day09.solution import Captain


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # A dot looks up an attribute or method on the object to its left.
    # In a call, name=value directs a value to that specific parameter.
    parser = argparse.ArgumentParser(description=__doc__)
    # Quotes delimit text. Python treats the characters between them as a string value.
    parser.add_argument('--name')
    parser.add_argument('--host', default='127.0.0.1')
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    parser.add_argument('--port', type=int, default=65432)
    args = parser.parse_args()
    # or evaluates the right operand only if the left one is falsy.
    session = Connection(args.host, args.port, args.name or input('Captain name: ').strip())
    # try encloses work that may raise. If an exception occurs, execution jumps to a matching
    # handler.
    try:
        # EDIT B — Replace (0, 0) with (9, 9). Both partners use the same fleet.
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        target = (0, 0)
        report = Captain(session).deploy_and_fire(training_fleet(), target)
        print('Remote session')
        print('Target:', target, 'Report:', report)
        input('Wait for your partner to finish. Press Enter to leave. ')
    # except handles the listed exception types. An as name, when present, refers to the
    # caught exception.
    except (ValueError, RuntimeError) as error:
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # Inside a literal, \n represents one newline character. It marks a line boundary.
        parser.exit(1, f'{error}\n')
    except (EOFError, KeyboardInterrupt):
        # pass is an empty statement. It satisfies the requirement for a block without
        # performing an action.
        pass
    # finally runs during cleanup whether the protected work succeeded or raised an
    # exception.
    finally:
        session.close()


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
