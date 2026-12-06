"""Selecting a lesson implementation

Learning goal
Follow the same scenario with and without --answer. Find which class is passed to the
scene and where a TODO is displayed.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- None represents the absence of a value. It is distinct from zero or an empty string.
- The right side of = is evaluated first. The target on the left receives that value.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import argparse


# A default after = supplies the parameter value when the caller omits it.
# A bare * in the parameter list makes the following parameters keyword-only.
def run(scenario, student, answer, *, configure=None):
    # Parentheses call the named function, method or class with the values inside them.
    # A dot looks up an attribute or method on the object to its left.
    parser = argparse.ArgumentParser()
    # Quotes delimit text. Python treats the characters between them as a string value.
    # In a call, name=value directs a value to that specific parameter.
    parser.add_argument('--answer', action='store_true', help='run the teacher reference')
    parser.add_argument('--smoke', action='store_true', help='stop after the first frame')
    # if evaluates its condition and runs the indented block when the result is true.
    # is not checks that two references point to different objects.
    if configure is not None:
        configure(parser)
    args = parser.parse_args()
    # try encloses work that may raise. If an exception occurs, execution jumps to a matching
    # handler.
    try:
        # A if condition else B is an expression: it evaluates just the chosen branch and
        # supplies that value.
        scenario(answer if args.answer else student, args)
    # except handles the listed exception types. An as name, when present, refers to the
    # caught exception.
    except NotImplementedError as exercise:
        print(exercise)
