"""Pack a shot command into JSON text."""
from teaching.lessons.day08.solution import Shot


def main():
    # EDIT A — Change the destination from (4, 1) to (6, 2).
    shot = Shot('Scout', 4, 1)
    signal = shot.to_json()
    print('Shot:', shot)
    print('Radio: ', signal)
    print('Text type:', type(signal).__name__)


if __name__ == '__main__':
    main()
