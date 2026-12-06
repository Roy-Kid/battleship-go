"""Translate between Python data and one JSON message."""
import json


def pack_shot(name, x, y):
    return json.dumps({'action': 'attack', 'name': name, 'x': x, 'y': y})


def read_shot(signal):
    message = json.loads(signal)
    return message['x'], message['y']
