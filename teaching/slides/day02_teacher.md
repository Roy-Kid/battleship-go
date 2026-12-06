# 第 2 课 · 数据结构 · 教师讲稿

用舰船对象组建舰队。Board 容纳舰船。每艘船知道自己的位置、朝向和占用的格子。Board.place 负责检查能否部署。

课前用 `python -m teaching.playground.day02 --answer` 运行参考答案。备好[课件](day02.html)、[学生练习](../playground/day02.py)和[分步演示](../lessons/day02/README.md)。

| 时间（分钟） | 活动 |
|---|---|
| 0–10 | 演示参考结果，请学生预测修改后的变化。 |
| 10–25 | 逐行跟踪下方示例，记录变量的值。 |
| 25–55 | 学生完成第一处 TODO，按 F5 并对照预期现象。 |
| 55–65 | 休息。 |
| 65–100 | 两人一组轮流操作，完成其余任务。 |
| 100–120 | 每人指出一行代码并解释观察到的结果。 |

```python
board = Board()
cruiser = Cruiser(3, 2, vertical=True)
board.place(cruiser)
print(cruiser.cells())
```

## 检查理解

- **A** 巡洋舰出现在新位置。
- **B** 船占据的三个格子向下排列。
- **C** 画面中出现两艘船。

哪个对象知道巡洋舰的长度？哪个对象检查舰船能否放在这里？
