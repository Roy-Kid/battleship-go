# 第 8 课 · 序列化 · 教师讲稿

通过无线电传输 Shot 对象。Shot 保存发送者和目标坐标。to_json 将它编码为文本，类方法 from_json 从文本创建一个新的 Shot。

课前用 `python -m teaching.playground.day08 --answer` 运行参考答案。备好[课件](day08.html)、[学生练习](../playground/day08.py)和[分步演示](../lessons/day08/README.md)。

| 时间（分钟） | 活动 |
|---|---|
| 0–10 | 演示参考结果，请学生预测修改后的变化。 |
| 10–25 | 逐行跟踪下方示例，记录变量的值。 |
| 25–55 | 学生完成第一处 TODO，按 F5 并对照预期现象。 |
| 55–65 | 休息。 |
| 65–100 | 两人一组轮流操作，完成其余任务。 |
| 100–120 | 每人指出一行代码并解释观察到的结果。 |

```python
shot = Shot("Alice", 3, 4)
received = Shot.from_json(shot.to_json())
print(received.name, received.x, received.y)
```

## 检查理解

- **A** 终端显示一条 JSON 消息。
- **B** 终端打印 (3, 4)，收发双方看到同一坐标。

两个不同的 Shot 对象怎样表示同一个目标？

## 双人实验

先在独立终端运行 `python -m teaching.lessons.day08.radio`，先启动接收端，再启动发送端。然后逐个运行以下命令。

```bash
python -m teaching.playground.day08 --connect 127.0.0.1 --name Bob --listen
python -m teaching.playground.day08 --connect 127.0.0.1 --name Alice
```
