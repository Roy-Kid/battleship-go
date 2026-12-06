"""用会话接口指挥本地游戏。"""
from teaching.session import LocalSession
from teaching.lessons.day06.practice import training_fleet


def main():
    session = LocalSession('Gold')
    session.ready(training_fleet())
    # 练习 A — 把本地目标改为 (4, 1)。
    target = (0, 0)
    session.attack(*target)
    print('Local session')
    print('Target:', target)
    print('Shot report:', session.state['shots'])
    print('My turn now:', session.state['my_turn'])


if __name__ == '__main__':
    main()
