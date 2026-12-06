"""Unpack JSON text into a usable command."""
from teaching.lessons.day08.solution import Shot


def main():
    # EDIT B — Change 6 to 8 inside the text. Keep the double quotes.
    signal = '{"action": "attack", "name": "Scout", "x": 6, "y": 2}'
    shot = Shot.from_json(signal)
    target = (shot.x, shot.y)
    print('Received:', signal)
    print('Decoded target:', target)
    print('Decoded x type:', type(shot.x).__name__)


if __name__ == '__main__':
    main()
