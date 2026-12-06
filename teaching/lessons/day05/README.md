# 第 5 课 · 封装

向棋盘查询一次射击的结果。receive_shot 验证目标并记录射击。shot_result 根据船的位置和已射击的格子判断结果。

打开 [day05.py](../../playground/day05.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day05`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 检查目标是否被船覆盖，空水面返回 miss。 | 向空水面射击得到 miss。 |
| B | 判断是否击沉时，把当前命中的格子也算进去。 | 连续命中侦察舰得到 hit、sunk；再次射击同一格会被拒绝。 |

## 课堂讨论

为什么要调用棋盘的方法来射击？

## 分步演示

- [让棋盘返回射击结果](increments/01_read_the_result.py)
- [记录目标并拒绝重复射击](increments/02_try_a_repeat.py)
- [命中最后一个格子，观察击沉结果](increments/03_sink_the_scout.py)
