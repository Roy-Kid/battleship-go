"""用元组选择一个格子。"""
from teaching.lab import Lab
from teaching.ship import Scout


def main():
    # 练习 A1/A2 — 改变起始格子，保存并重新运行。
    position = (2, 3)
    scout = Scout(*position)

    def draw(lab):
        position = (scout.x, scout.y)
        lab.outline(position[0], position[1], (255, 255, 255))
        lab.panel('Position tuple', f'position = {position}',
                  'First entry selects the column.', 'Second entry selects the row.')

    Lab('01 Tuple selects a board cell', 'Click a cell to replace the tuple.', fps=60).run(draw, click=scout.move_to)


if __name__ == '__main__':
    main()
