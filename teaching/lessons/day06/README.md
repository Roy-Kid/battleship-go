# 第 6 课 · 状态机

从部署舰队追踪到分出胜负。每个阶段只接受特定操作。交战期间，一次有效射击结束当前回合。

打开 [day06.py](../../playground/day06.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day06`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 在 next_player 中遍历 self.player_ids。 | 只有一方准备好时，比赛仍处在部署阶段。 |
| B | 返回另一位玩家的标识；没有对手时返回 None。 | 第一发之后轮到 Bob，最后一次命中时胜者得到 340 分。 |

## 课堂讨论

一方准备好后是什么阶段？Alice 开火后轮到谁？

## 分步演示

- [两支舰队准备就绪后开始交战](increments/01_lock_two_fleets.py)
- [一次有效射击之后轮到对方](increments/02_pass_the_turn.py)
- [与行动顺序固定的对手完成一局练习](increments/03_finish_the_match.py)
