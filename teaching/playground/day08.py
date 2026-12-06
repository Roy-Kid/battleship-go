"""Day 8 · Pack and read the coordinates of a shot."""
import json

from teaching.lessons.day08.solution import Shot
from teaching.lesson import run
from teaching.lessons.day08.scene import configure, show


class PracticeShot(Shot):
    def to_json(self):
        raise NotImplementedError('TODO A: Encode the sender, action and target with json.dumps.')

    @classmethod
    def from_json(cls, signal):
        raise NotImplementedError('TODO B: Decode the JSON and construct a shot with cls.')


if __name__ == '__main__':
    run(show, PracticeShot, Shot, configure=configure)
