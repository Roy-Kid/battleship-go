"""One possible fleet."""


def make_fleet():
    position = (3, 2)
    cruiser = {'position': position, 'length': 3, 'vertical': True}
    scout = {'position': (6, 5), 'length': 2, 'vertical': False}
    return [cruiser, scout]
