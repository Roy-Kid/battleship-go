# 第 7 课 · 算法

给电脑选一个尚未射击的目标。遍历所有格子，排除已经射击过的位置，再从候选格子中随机选择。

打开 [day07.py](../../playground/day07.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day07`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 遍历整个棋盘，只收集不在 tried 里的坐标。 | 候选列表只包含尚未射击的格子。 |
| B | 用 self.rng.choice 选择一个候选目标。 | 终端显示三个不同的目标，游戏使用这个对手。 |

## 课堂讨论

如果先随机选择再过滤，会遇到什么问题？

## 分步演示

- [从候选列表中随机选择目标](increments/01_pick_a_cell.py)
- [从候选列表排除已尝试的格子](increments/02_rule_out_repeats.py)
- [调整电脑对手思考的时间](increments/03_play_the_computer.py)
