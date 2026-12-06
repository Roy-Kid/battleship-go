"""从列表中选择并移动一条舰船记录。"""


from teaching.lab import Lab
from teaching.lessons.day02.records import can_place, draw_records


def main():
    # 练习 C1/C3 — 每一行都是一艘船的记录，修改列表下标切换舰船。
    fleet = [
        {'name': 'Scout', 'x': 2, 'y': 3, 'vertical': False},
        {'name': 'Cruiser', 'x': 5, 'y': 6, 'vertical': True},
    ]
    # 练习 C2 — 每一行都是一艘船的记录，修改列表下标切换舰船。
    selected = 0
    notice = 'Click a grid cell to change the data.'

    def click(x, y):
        nonlocal notice
        current = fleet[selected]
        candidate = {**current, 'x': x, 'y': y}
        # READ D — Reject invalid data before updating the record.
        if can_place(fleet, candidate, ignore=current['name']):
            current['x'], current['y'] = x, y
            notice = 'The selected ship moved.'
        else:
            notice = 'That move would overlap another ship or leave the board.'

    def key(name):
        nonlocal selected, notice
        if name in ('1', '2'):
            # READ C2 — Keys 1 and 2 choose list indices 0 and 1.
            selected = int(name) - 1
        if name == 'r':
            current = fleet[selected]
            candidate = {**current, 'vertical': not current['vertical']}
            if can_place(fleet, candidate, ignore=current['name']):
                current['vertical'] = candidate['vertical']
                notice = 'The selected ship turned.'
            else:
                notice = 'There is no room to rotate here.'

    def draw(lab):
        draw_records(lab, fleet, selected, 'Fleet list', notice)

    Lab('03 List places a fleet', 'Click to move. R rotates. Press 1 or 2 to select.', fps=60).run(
        draw, click=click, key=key)


if __name__ == '__main__':
    main()
