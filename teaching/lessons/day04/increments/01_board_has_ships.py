"""在棋盘上放置舰船对象。"""
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout, Cruiser


def main():
    board = Board()
    board.place(Scout(4, 1))
    # 练习 A — 取消注释，在同一个棋盘中增加一艘巡洋舰。
    # board.place(Cruiser(6, 2, vertical=True))

    def draw(lab):
        for ship in board.ships:
            lab.ship(ship)
        lab.panel('Board contains these ships', *(ship.name for ship in board.ships))

    Lab('Build a harbor', 'Add Cruiser and count the ships on screen.').run(draw)


if __name__ == '__main__':
    main()
