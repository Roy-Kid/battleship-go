"""选择新目标

本节知识点
跟踪哪些格子进入候选列表，已在 tried 中的坐标应当被跳过。

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- None 表示这里没有值，与数字零和空字符串有区别。
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 点号从左侧对象上查找指定的属性或方法。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import random

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import SIZE


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class ComputerOpponent:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    # 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
    def __init__(self, rng=None):
        # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
        # is 判断两个引用是否指向同一个对象。
        self.rng = random if rng is None else rng

    def choose_target(self, tried):
        # 方括号创建列表。列表保留插入顺序，也允许增删元素。
        choices = []
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        # range 依次给出整数，不包含终止值；range(3) 给出 0、1、2。
        for y in range(SIZE):
            for x in range(SIZE):
                # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
                cell = (x, y)
                # if 先检查条件，结果为真时才执行下面缩进的代码块。
                # not in 在集合或序列中找不到该值时得到 True。
                # 如果 cell 是 (2, 3)，检查 tried 里是否已有这一对坐标。只有未射击的格子才会执行 append。
                if cell not in tried:
                    choices.append(cell)
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        return self.rng.choice(choices)
