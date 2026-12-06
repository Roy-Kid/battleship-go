# 第 10 课 · 测试

用测试对象验证射击计数器。每个 RepeatShotTest 使用独立的计数器。测试连续向同一格射击两次，再检查有效次数。

打开 [day10.py](../../playground/day10.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day10`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 在 test_count 中断言 self.counter.count 等于一。 | 棋盘拒绝重复射击，但有缺陷的计数器得到二，断言失败。 |
| B | 棋盘接受射击后再增加计数。 | 计数为一，终端打印 PASS。 |

## 课堂讨论

哪个对象拒绝重复射击？哪个对象负责检查计数？

## 分步演示

- [把对射击结果的预测写成断言](increments/01_predict_a_result.py)
- [重现重复射击导致的计数错误](increments/02_find_a_bug.py)
- [在双人演示前检验游戏规则](increments/check_game.py)
