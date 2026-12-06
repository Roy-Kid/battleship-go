# 第 3 课 · 类与继承 · 教师讲稿

分别向两艘船下达命令。类定义属性和方法，各实例保存自己的属性。子类可以使用父类的初始化逻辑和方法。

课前用 `python -m teaching.playground.day03 --answer` 运行参考答案。备好[课件](day03.html)、[学生练习](../playground/day03.py)和[分步演示](../lessons/day03/README.md)。

| 时间（分钟） | 活动 |
|---|---|
| 0–10 | 演示参考结果，请学生预测修改后的变化。 |
| 10–25 | 逐行跟踪下方示例，记录变量的值。 |
| 25–55 | 学生完成第一处 TODO，按 F5 并对照预期现象。 |
| 55–65 | 休息。 |
| 65–100 | 两人一组轮流操作，完成其余任务。 |
| 100–120 | 每人指出一行代码并解释观察到的结果。 |

```python
class Cruiser(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Cruiser', x, y, 1, 3, vertical)
```

## 检查理解

- **A** 两艘船各自记住自己的属性。
- **B** 只有收到旋转命令的船改变方向。
- **C** 巡洋舰具有固定尺寸，并继承了 rotate 方法。

调用 scout.rotate() 时 self 指向谁？Cruiser 继承了什么？
