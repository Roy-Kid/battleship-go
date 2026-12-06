"""第 6 课 · 从部署舰队追踪到分出胜负。"""
from teaching.lessons.day06.scene import show
from teaching.lesson import run
from teaching.match import Match


class PracticeMatch(Match):
    def next_player(self, identity):
        # TODO A: 在 next_player 中遍历 self.player_ids。
        # TODO B: 返回另一位玩家的标识；没有对手时返回 None。
        raise NotImplementedError('TODO A: 在 next_player 中遍历 self.player_ids。')


if __name__ == '__main__':
    run(show, PracticeMatch, Match)
