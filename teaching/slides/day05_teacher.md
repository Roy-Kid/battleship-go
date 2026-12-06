# 第 5 课 · 封装 · 教师讲稿

向棋盘查询一次射击的结果。receive_shot 验证目标并记录射击。shot_result 根据船的位置和已射击的格子判断结果。

课前用 `python -m teaching.playground.day05 --answer` 运行参考答案。备好[课件](day05.html)、[学生练习](../playground/day05.py)和[分步演示](../lessons/day05/README.md)。

| 时间（分钟） | 活动 |
|---|---|
| 0–10 | 演示参考结果，请学生预测修改后的变化。 |
| 10–25 | 逐行跟踪下方示例，记录变量的值。 |
| 25–55 | 学生完成第一处 TODO，按 F5 并对照预期现象。 |
| 55–65 | 休息。 |
| 65–100 | 两人一组轮流操作，完成其余任务。 |
| 100–120 | 每人指出一行代码并解释观察到的结果。 |

```python
result = board.receive_shot(4, 4)
print(result['kind'])
```

## 检查理解

- **A** 向空水面射击得到 miss。
- **B** 连续命中侦察舰得到 hit、sunk；再次射击同一格会被拒绝。

为什么要调用棋盘的方法来射击？
