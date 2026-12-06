"""第 2 课 · 选择、移动和部署舰船

本节知识点
坐标标出一个格子，船知道自己的形状，棋盘判断整艘船能否放下。

运行前先想一想
一艘长三格的巡洋舰从 (3, 2) 开始。画出旋转前后它占据的格子。

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 引号圈出文字，里面的字符组成字符串值。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import Board


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Harbor:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    # 参数名前的 * 把额外的位置参数收集为元组。
    def __init__(self, *ships):
        # 点号从左侧对象上查找指定的属性或方法。
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        self.board = Board()
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for ship in ships:
            # if 先检查条件，结果为真时才执行下面缩进的代码块。
            # not 将后面表达式的真假取反。
            if not self.board.place(ship):
                # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
                # f 字符串会计算花括号中的表达式，把值嵌入文字。
                raise ValueError(f'Cannot place {ship.name}')
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        self.selected = 0
        self.notice = ''

    def click(self, x, y):
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        ship = self.board.ships[self.selected]
        ship.move_to(x, y)
        self.place(ship)

    def place(self, ship):
        # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
        self.notice = 'Accepted' if self.board.place(ship) else 'Outside the board or overlapping'

    def key(self, key):
        # and 只在左边为真值时才计算右边。
        # in 判断元素是否属于集合或序列；对于字典，它检查键。
        # < 和 > 比较大小，加上等号表示包含边界值。
        if key in ('1', '2') and int(key) <= len(self.board.ships):
            # 减号从左边的值中减去右边的值。
            self.selected = int(key) - 1
        # 前面的分支没有命中时，elif 才检查下一个条件。
        # == 比较两个值是否相等，结果为布尔值。
        elif key == 'r':
            ship = self.board.ships[self.selected]
            ship.rotate()
            self.place(ship)

    def draw(self, lab):
        # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
        # enumerate 同时给出序号和元素，序号默认从零开始。
        for index, ship in enumerate(self.board.ships):
            # 调用中的 名称=值 将这个值传给指定参数。
            lab.ship(ship, selected=index == self.selected)
        current = self.board.ships[self.selected]
        lab.panel(current.name, f'Position: {(current.x, current.y)}',
                  f'Occupied cells: {current.cells()}', self.notice)
