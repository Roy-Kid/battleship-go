# 第 9 课 · 接口 · 教师讲稿

为舰长提供本地或远程会话。Captain 持有会话。deploy_and_fire 通过同一接口完成部署、等待回合、射击并获取结果。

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
session = LocalSession("Alice")
captain = Captain(session)
report = captain.deploy_and_fire(Board.random_fleet().ships, (3, 4))
print(report["kind"])
```

## 检查理解

- **A** 两种模式都可以提交舰队。
- **B** 两种模式都能得到同一目标的射击结果。

更换会话对象后，游戏规则在哪里执行？

## 双人实验

先在独立终端运行 `python -m teaching.server`，两位玩家使用不同的名字加入。然后逐个运行以下命令。

```bash
python -m teaching.playground.day09 --connect 127.0.0.1 --name Alice
python -m teaching.playground.day09 --connect 127.0.0.1 --name Bob
```
