"""第 9 课 · 通过本地会话和远程会话下达相同命令。"""
from teaching.lessons.day09 import solution
from teaching.lessons.day09.scene import configure, show
from teaching.lesson import run


def lock_fleet(session, fleet):
    # TODO A: 在 lock_fleet 中调用会话的 ready 方法。
    raise NotImplementedError('TODO A: 在 lock_fleet 中调用会话的 ready 方法。')


def fire(session, x, y):
    # TODO B: 在 fire 中调用会话的 attack 方法。
    raise NotImplementedError('TODO B: 在 fire 中调用会话的 attack 方法。')


if __name__ == '__main__':
    run(show, (lock_fleet, fire), (solution.lock_fleet, solution.fire), configure=configure)
