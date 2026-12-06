"""Lesson 10 · Student exercise · Counting accepted shots

Learning goal
A regression test gives the same inputs to the counter and compares the observed count
with the rule.
Trace the order of +=, the board method call and return. A raised exception skips later
statements and the test checks the state left behind.

Predict before running
One shot succeeds and the same shot raises an exception. Trace the count if the update
runs before the board call.

Notation used below
- A dot looks up an attribute or method on the object to its left.
- A whole-number literal supplies an int, as used for cell counts and coordinates.
- Quotes delimit text. Python treats the characters between them as a string value.

Trace on paper
    before = 1
    after = before + 1
Here after is 2. If a repeat is rejected, which value should the counter still hold?
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day10.solution import RepeatShotTest, ShotCounter
from teaching.lesson import run
from teaching.lessons.day10.scene import show


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class PracticeCounter(ShotCounter):
    # def names a block of instructions. Its body runs when called. The colon and indentation
    # mark the body.
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    def fire(self, x, y):
        # TODO B: Count the shot after the board accepts it.
        # An augmented assignment combines the old value with the right operand and stores
        # the result in the target.
        # + adds numbers or joins compatible sequences, depending on the operands.
        # At this breakpoint, predict the count if the next line raises ValueError. Which
        # change has already happened?
        self.count += 1
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        # Parentheses call the named function, method or class with the values inside them.
        return self.board.receive_shot(x, y)


class PracticeTest(RepeatShotTest):
    # The right side of = is evaluated first. The target on the left receives that value.
    # At class indentation, assignment creates an attribute shared through the class. Here it
    # selects the model the test constructs.
    counter_type = PracticeCounter

    # assertEqual(observed, expected) compares two values. In this experiment setUp has
    # already tried the same shot twice; inspect the counter before predicting the result.
    def test_count(self):
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        # NotImplementedError marks an unfinished exercise. The message identifies the task
        # to complete.
        raise NotImplementedError('TODO A: Assert that only one shot counted.')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # With F5, show receives the student implementation; --answer selects the reference.
    run(show, PracticeTest, RepeatShotTest)
