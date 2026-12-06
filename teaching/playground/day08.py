"""Lesson 8 · Student exercise · Sending a Shot as JSON

Learning goal
A Shot carries a sender and a target. JSON text can travel to another process, which
rebuilds the data.
An instance method starts with a particular shot (self). A class method starts with the
class (cls) so it can build a new shot from a message.

Predict before running
Follow (3, 4) from Python values into a message and back. Where is the value text, and
where is it a number?

Notation used below
- Parentheses call the named function, method or class with the values inside them.
- Quotes delimit text. Python treats the characters between them as a string value.

Trace on paper
    text = json.dumps({'x': 3})
    json.loads(text)['x']
The first line produces text. The second looks up a field in the decoded dictionary and
returns the integer 3.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import json

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day08.solution import Shot
from teaching.lesson import run
from teaching.lessons.day08.scene import configure, show


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class PracticeShot(Shot):
    # def names a block of instructions. Its body runs when called. The colon and indentation
    # mark the body.
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Build a dictionary with quoted keys. json.dumps turns the dictionary into text. On the
    # way back, json.loads supplies a dictionary whose fields can be read by key.
    def to_json(self):
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        # NotImplementedError marks an unfinished exercise. The message identifies the task
        # to complete.
        raise NotImplementedError('TODO A: Encode the sender, action and target with json.dumps.')

    # @classmethod binds the class to cls. Calling cls(...) constructs an instance of the
    # class that received the call.
    @classmethod
    # signal is text on entry. Read its named fields after decoding, then use cls to
    # reconstruct a shot of the receiving type.
    def from_json(cls, signal):
        raise NotImplementedError('TODO B: Decode the JSON and construct a shot with cls.')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # In a call, name=value directs a value to that specific parameter.
    # With F5, show receives the student implementation; --answer selects the reference.
    run(show, PracticeShot, Shot, configure=configure)
