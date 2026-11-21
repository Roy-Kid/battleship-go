"""Pack a shot command into JSON text."""
import json


def main():
    # EDIT A — Change the destination from (4, 1) to (6, 2).
    command = {'action': 'attack', 'x': 4, 'y': 1}
    signal = json.dumps(command)
    print('Python:', command)
    print('Radio: ', signal)
    print('Text type:', type(signal).__name__)


if __name__ == '__main__':
    main()
