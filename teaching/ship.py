"""舰船的几何形状

本节知识点
画出同一艘船旋转前后的占用格。观察船头坐标与船身方向。

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 引号圈出文字，里面的字符组成字符串值。
"""

# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Ship:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    # 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
    def __init__(self, name, x, y, width, length, vertical=False):
        # 赋值先计算等号右边，再把结果绑定到左边的目标。
        # 点号从左侧对象上查找指定的属性或方法。
        self.name = name
        self.x = x
        self.y = y
        self.width = width
        self.length = length
        self.vertical = vertical

    def move_to(self, x, y):
        # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
        # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
        self.x, self.y = x, y

    def rotate(self):
        # not 将后面表达式的真假取反。
        self.vertical = not self.vertical

    def cells(self):
        # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
        columns, rows = (self.width, self.length) if self.vertical else (self.length, self.width)
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        # 读推导式时先看 for 从哪里取值，再看 if 筛选哪些值，最后看开头生成什么。
        # + 对数字做加法，对兼容的序列做拼接。
        # range 依次给出整数，不包含终止值；range(3) 给出 0、1、2。
        return [(self.x + column, self.y + row)
                for row in range(rows) for column in range(columns)]


# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class Carrier(Ship):
    def __init__(self, x, y, vertical=False):
        # super() 用来找到继承的方法，调用时操作的仍是当前这个实例。
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        super().__init__('Carrier', x, y, 1, 4, vertical)


class Cruiser(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Cruiser', x, y, 1, 3, vertical)


class Scout(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Scout', x, y, 1, 2, vertical)


# 字典保存键和值的对应关系，冒号把一个键和它的值分开。
FLEET = {'Carrier': Carrier, 'Cruiser': Cruiser, 'Scout': Scout}
