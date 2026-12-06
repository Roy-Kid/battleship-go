from dataclasses import dataclass
import json


@dataclass
class Shot:
    name: str
    x: int
    y: int

    def message(self):
        return {'action': 'attack', 'name': self.name, 'x': self.x, 'y': self.y}

    def to_json(self):
        return json.dumps(self.message())

    @classmethod
    def from_json(cls, signal):
        message = json.loads(signal)
        return cls(message['name'], message['x'], message['y'])
