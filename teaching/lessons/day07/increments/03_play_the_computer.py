"""调整电脑对手思考的时间。"""
import argparse
from teaching.game import Game
from teaching.session import LocalSession
from teaching.opponent import ComputerOpponent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--name', default='Captain')
    parser.add_argument('--smoke', action='store_true')
    args = parser.parse_args()

    opponent = ComputerOpponent()
    # 练习 C — 把暂停时间改为 1.2 秒，观察回合交替。
    session = LocalSession(args.name, opponent, delay=0.55)
    Game(session).run(smoke=args.smoke)


if __name__ == '__main__':
    main()
