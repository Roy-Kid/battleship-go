"""Lesson 9 · Student exercise · One captain, two session types

Learning goal
A captain uses a session to give orders. Local and remote sessions accept the same
commands, but a remote reply takes time.
Follow self.session through deployment and firing. A lambda describes a condition that
can be checked again as new snapshots arrive.

Predict before running
Before attacking, find the state that proves it is this captain's turn. When is a shot
result available?

Notation used below
- Parentheses call the named function, method or class with the values inside them.
- A dot looks up an attribute or method on the object to its left.
- Quotes delimit text. Python treats the characters between them as a string value.

Trace on paper
    ready = lambda state: state['phase'] == 'placement'
    ready({'phase': 'battle'})
This call returns False. The same predicate can be called again with a newer snapshot.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day09.solution import Captain
from teaching.lesson import run
from teaching.lessons.day09.scene import configure, show


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class PracticeCaptain(Captain):
    # def names a block of instructions. Its body runs when called. The colon and indentation
    # mark the body.
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    def deploy_and_fire(self, fleet, target):
        # lambda builds a small function from one expression. Everything after its colon is
        # the result of a later call.
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        # == compares values and gives a Boolean result.
        # Read lambda state: ... as a question saved for later. Each time wait_for has a
        # snapshot, it asks whether state['phase'] equals 'placement'.
        self.wait_for(lambda state: state['phase'] == 'placement')
        # TODO A: Submit the fleet and wait for your turn.
        # TODO B: Attack, wait for the shot report and return its result.
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        # NotImplementedError marks an unfinished exercise. The message identifies the task
        # to complete.
        raise NotImplementedError('TODO A: self.session.ready(fleet)')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # In a call, name=value directs a value to that specific parameter.
    # With F5, show receives the student implementation; --answer selects the reference.
    run(show, PracticeCaptain, Captain, configure=configure)
