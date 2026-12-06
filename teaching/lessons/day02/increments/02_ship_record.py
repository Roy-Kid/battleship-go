"""Change the fields of one ship dictionary."""


from teaching.lab import Lab
from teaching.lessons.day02.records import can_place, draw_records


def main():
    # EDIT B1–B3 — Work in the same dictionary for all three edits.
    ship = {
        'name': 'Scout',
        'x': 2,
        'y': 3,
        'vertical': False,
    }
    notice = 'Click a grid cell to change the data.'

    def click(x, y):
        nonlocal notice
        candidate = {**ship, 'x': x, 'y': y}
        if can_place([ship], candidate, ignore=ship['name']):
            # READ B4 — A legal click updates the position fields.
            ship['x'], ship['y'] = x, y
            notice = 'Position updated in the dictionary.'
        else:
            notice = 'That placement would take the ship outside the board.'

    def key(name):
        nonlocal notice
        if name == 'r':
            candidate = {**ship, 'vertical': not ship['vertical']}
            if can_place([ship], candidate, ignore=ship['name']):
                # READ B2 — R updates the orientation field.
                ship['vertical'] = candidate['vertical']
                notice = 'Orientation updated in the dictionary.'
            else:
                notice = 'There is no room to rotate here.'

    def draw(lab):
        draw_records(lab, [ship], 0, 'Ship dictionary', notice)

    Lab('02 Dictionary places a ship', 'Click to move. Press R to rotate.', fps=60).run(
        draw, click=click, key=key)


if __name__ == '__main__':
    main()
