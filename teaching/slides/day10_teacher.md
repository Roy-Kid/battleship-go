# 第 10 课 · 测试 · 教师讲稿

用测试对象验证射击计数器。每个 RepeatShotTest 使用独立的计数器。测试连续向同一格射击两次，再检查有效次数。

课前用 `python -m teaching.playground.day10 --answer` 运行参考答案。备好[课件](day10.html)、[学生练习](../playground/day10.py)和[分步演示](../lessons/day10/README.md)。

| 时间（分钟） | 活动 |
|---|---|
| 0–10 | 演示参考结果，请学生预测修改后的变化。 |
| 10–25 | 逐行跟踪下方示例，记录变量的值。 |
| 25–55 | 学生完成第一处 TODO，按 F5 并对照预期现象。 |
| 55–65 | 休息。 |
| 65–100 | 两人一组轮流操作，完成其余任务。 |
| 100–120 | 每人指出一行代码并解释观察到的结果。 |

```python
class RepeatShotTest(TestCase):
    # setUp 连续两次向同一格射击。
    def test_count(self):
        self.assertEqual(self.counter.count, 1)
```

## 检查理解

- **A** 棋盘拒绝重复射击，但有缺陷的计数器得到二，断言失败。
- **B** 计数为一，终端打印 PASS。

哪个对象拒绝重复射击？哪个对象负责检查计数？
