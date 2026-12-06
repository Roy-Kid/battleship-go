# 第 3 课 · 类与继承

分别向两艘船下达命令。类定义属性和方法，各实例保存自己的属性。子类可以使用父类的初始化逻辑和方法。

打开 [day03.py](../../playground/day03.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day03`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 在 self 上保存名称、坐标、宽度、长度和朝向。 | 两艘船各自记住自己的属性。 |
| B | 在 rotate 中切换 self.vertical。 | 只有收到旋转命令的船改变方向。 |
| C | 用 super() 初始化宽一格、长三格的 Cruiser。 | 巡洋舰具有固定尺寸，并继承了 rotate 方法。 |

## 课堂讨论

调用 scout.rotate() 时 self 指向谁？Cruiser 继承了什么？

## 分步演示

- [从坐标创建侦察舰对象](increments/01_make_a_ship.py)
- [调用方法向一艘船下达命令](increments/02_give_an_order.py)
- [分别控制同一个类的两个实例](increments/03_command_two_ships.py)
