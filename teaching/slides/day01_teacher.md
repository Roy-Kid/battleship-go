# 第 1 课 · 变量与运算 · 教师讲稿

用对象的状态控制舰船。每个 ShipSprite 独立保存位置、尺寸和角度。调用 rotate 会改变接收命令的那个实例。

课前用 `python -m teaching.playground.day01 --answer` 运行参考答案。备好[课件](day01.html)、[学生练习](../playground/day01.py)和[分步演示](../lessons/day01/README.md)。

| 时间（分钟） | 活动 |
|---|---|
| 0–10 | 演示参考结果，请学生预测修改后的变化。 |
| 10–25 | 逐行跟踪下方示例，记录变量的值。 |
| 25–55 | 学生完成第一处 TODO，按 F5 并对照预期现象。 |
| 55–65 | 休息。 |
| 65–100 | 两人一组轮流操作，完成其余任务。 |
| 100–120 | 每人指出一行代码并解释观察到的结果。 |

```python
first = ShipSprite(200, 180)
second = ShipSprite(400, 180)
first.rotate()
print(first.angle, second.angle)  # 90 0
```

## 检查理解

- **A** x 增大时船向右移动，y 增大时船向下移动。
- **B** 宽度和高度越小，画出来的船越小。
- **C** 每按一次 R，船旋转四分之一圈。

第一艘船旋转时，第二艘的角度会变吗？
