# 第 4 课 · 对象组合

把舰队放进棋盘。Board 包含多艘 Ship。每艘船计算自己占据的格子，棋盘检查边界和冲突。

打开 [day04.py](../../playground/day04.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day04`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 在 can_place 中收集其他船占用的格子。 | 移动时可以再次使用这艘船原先占据的格子。 |
| B | 逐格检查边界和重叠。 | 越界或重叠返回 False，空位返回 True。 |

## 课堂讨论

谁知道船的尺寸？谁负责判断两艘船是否重叠？

## 分步演示

- [在棋盘上放置舰船对象](increments/01_board_has_ships.py)
- [让棋盘检查一艘船是否越界](increments/02_check_the_edge.py)
- [让两艘船遵守同一套部署规则](increments/03_share_the_harbor.py)
