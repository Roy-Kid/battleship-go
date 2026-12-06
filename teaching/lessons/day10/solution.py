"""第 10 课 · 参考实现

本节知识点
回归测试重复相同的操作，把实际计数与游戏规则规定的计数进行比较。

运行前先想一想
一次射击成功，重复射击抛出异常。如果先加一再请求棋盘处理，两次操作后计数是多少？

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 赋值先计算等号右边，再把结果绑定到左边的目标。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from unittest import TestCase

from teaching.board import Board


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class ShotCounter:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self):
        # 点号从左侧对象上查找指定的属性或方法。
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        self.board = Board()
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        self.count = 0

    def fire(self, x, y):
        result = self.board.receive_shot(x, y)
        # 复合赋值用目标的旧值与右侧运算，再将结果存回目标。
        # + 对数字做加法，对兼容的序列做拼接。
        self.count += 1
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        return result


# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class RepeatShotTest(TestCase):
    # 在类的缩进层级赋值会定义类属性。这里用它选择测试将创建的计数器类型。
    counter_type = ShotCounter

    def setUp(self):
        self.counter = self.counter_type()
        self.counter.fire(4, 5)
        # with 进入一个上下文，离开代码块时自动退出，发生异常时也会执行退出操作。
        with self.assertRaises(ValueError):
            self.counter.fire(4, 5)
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        # 引号圈出文字，里面的字符组成字符串值。
        print(f'Count after one valid shot and one repeat: {self.counter.count}')

    def test_count(self):
        self.assertEqual(self.counter.count, 1)
