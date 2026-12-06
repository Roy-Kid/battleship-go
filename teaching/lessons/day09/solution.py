"""Lesson 9 · Reference implementation

Learning goal
A captain uses a session to give orders. Local and remote sessions accept the same
commands, but a remote reply takes time.

Predict before running
Before attacking, find the state that proves it is this captain's turn. When is a shot
result available?

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import time


# class defines a new type. Indentation groups its methods and attributes.
class Captain:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self, session):
        # The right side of = is evaluated first. The target on the left receives that value.
        # A dot looks up an attribute or method on the object to its left.
        self.session = session

    # A default after = supplies the parameter value when the caller omits it.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    def wait_for(self, condition, seconds=60):
        # Parentheses call the named function, method or class with the values inside them.
        # + adds numbers or joins compatible sequences, depending on the operands.
        deadline = time.monotonic() + seconds
        # while checks its condition before each iteration and repeats while it remains true.
        # < and > compare ordered values. Adding = includes the endpoint.
        while time.monotonic() < deadline:
            self.session.tick()
            state = self.session.state
            # if evaluates its condition and runs the indented block when the result is true.
            # or evaluates the right operand only if the left one is falsy.
            # and evaluates the right operand only if the left one is truthy.
            # value[key] reads or updates one entry. A sequence uses an index starting at
            # zero; a dictionary uses a key.
            # == compares values and gives a Boolean result.
            if self.session.fatal or self.session.error or (state and state['phase'] == 'disconnected'):
                # raise interrupts normal execution with an exception. A matching except
                # block can handle it.
                raise RuntimeError(self.session.error or 'The other captain disconnected.')
            if state and condition(state):
                # return immediately ends this call and hands the result back to its caller.
                # A bare return hands back None.
                return state
            # A decimal-point literal represents a floating-point number.
            time.sleep(0.05)
        raise RuntimeError('Timed out waiting for the other captain.')

    def deploy_and_fire(self, fleet, target):
        # lambda builds a small function from one expression. Everything after its colon is
        # the result of a later call.
        self.wait_for(lambda state: state['phase'] == 'placement')
        # not reverses the truth value of the expression that follows.
        if not self.session.ready(fleet):
            raise RuntimeError('The fleet was not submitted.')
        self.wait_for(lambda state: state['my_turn'])
        # * in a call unpacks an iterable into separate positional arguments, in order.
        if not self.session.attack(*target):
            raise RuntimeError('The shot was not submitted.')
        state = self.wait_for(lambda state: bool(state['shots']))
        # Read the lookups in order: 'shots' selects the list, 0 selects its first shot,
        # and 2 selects the result field from that shot.
        return state['shots'][0][2]
