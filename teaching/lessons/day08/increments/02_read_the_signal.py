"""Unpack JSON text into a usable command."""
import json


def main():
    # EDIT B — Change 6 to 8 inside the text. Keep the double quotes.
    signal = '{"action": "attack", "x": 6, "y": 2}'
    command = json.loads(signal)
    target = (command['x'], command['y'])
    print('Received:', signal)
    print('Decoded target:', target)
    print('Decoded x type:', type(command['x']).__name__)


if __name__ == '__main__':
    main()
