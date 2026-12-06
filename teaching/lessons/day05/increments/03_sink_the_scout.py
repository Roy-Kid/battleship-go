"""命中最后一个格子，观察击沉结果。"""
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout


def main():
    board = Board()
    # 练习 C — 把 False 改为 True，预测侦察舰占据的两个格子。
    board.place(Scout(4, 1, vertical=False))
    message = 'Can you sink Scout in exactly two shots?'

    def shoot(x, y):
        nonlocal message
        try:
            result = board.receive_shot(x, y)
            message = f"{(x, y)}: {result['kind'].upper()}"
        except ValueError as error:
            message = str(error)

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship)
        lab.shots(board.shot_report())
        stats = board.statistics()
        lab.panel(message, f"Hits: {stats['hits']}   Sunk: {stats['sunk']}", f"Score: {stats['score']}")

    Lab('Sink the Scout', 'Click both ship cells and compare their markers.').run(draw, click=shoot)


if __name__ == '__main__':
    main()
