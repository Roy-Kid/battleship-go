# 第 9 课 · 接口 · 教师讲稿

通过本地会话和远程会话下达相同命令。两种会话都提供 ready 和 attack。本地会话直接调用比赛对象，远程会话将命令发送到服务端。

课前用 `python -m teaching.playground.day09 --answer` 运行参考答案。备好[课件](day09.html)、[学生练习](../playground/day09.py)和[分步演示](../lessons/day09/README.md)。

| 时间（分钟） | 活动 |
|---|---|
| 0–10 | 演示参考结果，请学生预测修改后的变化。 |
| 10–25 | 逐行跟踪下方示例，记录变量的值。 |
| 25–55 | 学生完成第一处 TODO，按 F5 并对照预期现象。 |
| 55–65 | 休息。 |
| 65–100 | 两人一组轮流操作，完成其余任务。 |
| 100–120 | 每人指出一行代码并解释观察到的结果。 |

```python
session.ready(fleet)
session.attack(3, 4)
```

## 检查理解

- **A** 两种模式都可以提交舰队。
- **B** 两种模式都能得到同一目标的射击结果。

单人游戏和联机游戏分别在哪里执行规则？

## 双人实验

先在独立终端运行 `python -m teaching.server`，两位玩家使用不同的名字加入。然后逐个运行以下命令。

```bash
python -m teaching.playground.day09 --connect 127.0.0.1 --name Alice
python -m teaching.playground.day09 --connect 127.0.0.1 --name Bob
```
