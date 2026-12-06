"""第 9 课 · 通过本地会话和远程会话下达相同命令。"""
from teaching.lessons.day09.solution import Captain
from teaching.lesson import run
from teaching.lessons.day09.scene import configure, show


class PracticeCaptain(Captain):
    def deploy_and_fire(self, fleet, target):
        self.wait_for(lambda state: state['phase'] == 'placement')
        # TODO A: 提交舰队，等待己方回合。
        # TODO B: 射击，等待报告并返回本次射击结果。
        raise NotImplementedError('TODO A: self.session.ready(fleet)')


if __name__ == '__main__':
    run(show, PracticeCaptain, Captain, configure=configure)
