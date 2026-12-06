"""从坐标创建侦察舰对象。"""
from teaching.lab import Lab
from teaching.ship import Scout


def main():
    # 练习 A — 把起始坐标从 (4, 1) 改为 (2, 3)。
    scout = Scout(4, 1)

    def draw(lab):
        lab.ship(scout, selected=True)
        lab.panel('One Ship object', f'Name: {scout.name}', f'Start: {(scout.x, scout.y)}',
                  f'Cells: {scout.cells()}')

    Lab('Make a Scout', 'Change the starting coordinates. Save and run again.').run(draw)


if __name__ == '__main__':
    main()
