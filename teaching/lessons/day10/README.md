# 第 10 课 · 测试

重现计数错误，并验证修复结果。回归测试记录预期行为。一次请求被拒绝时，计数只应包含已接受的射击。

打开 [day10.py](../../playground/day10.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day10`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 先写断言，检查一次有效射击后计数是否为一。 | 棋盘拒绝重复射击，但有缺陷的计数器得到二，断言失败。 |
| B | 把计数更新放在 receive_shot 成功返回之后。 | 计数为一，终端打印 PASS。 |

## 课堂讨论

receive_shot 抛出异常时会跳过哪一行？

## 分步演示

- [把对射击结果的预测写成断言](increments/01_predict_a_result.py)
- [重现重复射击导致的计数错误](increments/02_find_a_bug.py)
- [在双人演示前检验游戏规则](increments/check_game.py)
