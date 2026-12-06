"""棋盘坐标与部署

本节知识点
把候选位置与其他船占用的格子对照。移动被拒绝后，棋盘里保存的是哪个位置？

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
- None 表示这里没有值，与数字零和空字符串有区别。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from copy import copy
# import 加载模块，随后用模块名和点号访问其中的工具。
import random

from teaching.ship import FLEET

# 赋值先计算等号右边，再把结果绑定到左边的目标。
# 直接写出的整数字面量表示 int，可用于格数、坐标等。
SIZE = 10


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Board:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self):
        # 点号从左侧对象上查找指定的属性或方法。
        # 字典保存键和值的对应关系，冒号把一个键和它的值分开。
        self._ships = {}
        self._shots = {}

    # @property 让调用方像读取属性一样取得计算结果，不需要圆括号。
    @property
    def ships(self):
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        # 生成器表达式在使用者需要时才逐个产生值。
        return tuple(copy(ship) for ship in self._ships.values())

    @property
    def complete(self):
        # == 比较两个值是否相等，结果为布尔值。
        return self._ships.keys() == FLEET.keys()

    def inside(self, x, y):
        # and 只在左边为真值时才计算右边。
        # is 判断两个引用是否指向同一个对象。
        # 连续比较要求每一对相邻值都满足写出的比较关系。
        # < 和 > 比较大小，加上等号表示包含边界值。
        return type(x) is int and type(y) is int and 0 <= x < SIZE and 0 <= y < SIZE

    def can_place(self, ship):
        # 读推导式时先看 for 从哪里取值，再看 if 筛选哪些值，最后看开头生成什么。
        # != 在两个值不相等时得到 True。
        occupied = {cell for other in self.ships
                    if other.name != ship.name for cell in other.cells()}
        # all 检查是否每项都满足条件，遇到第一个假值就停止。
        # not in 在集合或序列中找不到该值时得到 True。
        # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
        return all(self.inside(x, y) and (x, y) not in occupied for x, y in ship.cells())

    def place(self, ship):
        ship_type = FLEET.get(ship.name)
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # or 只在左边为假值时才计算右边。
        # not 将后面表达式的真假取反。
        if self._shots or ship_type is None or not self.can_place(ship):
            # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
            return False
        expected = ship_type(0, 0)
        if (ship.width, ship.length) != (expected.width, expected.length):
            return False
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        self._ships[ship.name] = copy(ship)
        return True

    @property
    def defeated(self):
        # in 判断元素是否属于集合或序列；对于字典，它检查键。
        return bool(self._ships) and all(
            cell in self._shots for ship in self._ships.values() for cell in ship.cells()
        )

    # @classmethod 把接收调用的类传给 cls；cls(...) 创建该类的实例。
    @classmethod
    # 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
    def random_fleet(cls, rng=None):
        # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
        rng = random if rng is None else rng
        board = cls()
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for ship_type in FLEET.values():
            # range 依次给出整数，不包含终止值；range(3) 给出 0、1、2。
            candidates = [ship_type(x, y, vertical)
                          for x in range(SIZE) for y in range(SIZE)
                          for vertical in (False, True)]
            choices = [ship for ship in candidates if board.can_place(ship)]
            board.place(rng.choice(choices))
        return board

    @property
    def targeted_cells(self):
        return set(self._shots)

    def receive_shot(self, x, y):
        if not self.inside(x, y):
            # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
            # 引号圈出文字，里面的字符组成字符串值。
            raise ValueError('Aim inside the board.')
        target = (x, y)
        # Reject a repeat before changing the board.
        if target in self._shots:
            raise ValueError('Already fired here. Choose another cell.')
        result = self.shot_result(target)
        self._shots[target] = result
        return result.copy()

    def shot_result(self, target):
        tried = self.targeted_cells
        for ship in self.ships:
            covered = ship.cells()
            if target in covered:
                sunk = all(cell == target or cell in tried for cell in covered)
                return {'kind': 'sunk' if sunk else 'hit', 'ship': ship.name}
        return {'kind': 'miss', 'ship': None}

    def shot_report(self):
        # 方括号创建列表。列表保留插入顺序，也允许增删元素。
        return [[x, y, shot.copy()] for (x, y), shot in self._shots.items()]

    def statistics(self):
        shots = len(self._shots)
        hits = sum(shot['kind'] != 'miss' for shot in self._shots.values())
        sunk = sum(shot['kind'] == 'sunk' for shot in self._shots.values())
        # 两个操作数之间的 * 用于乘法，也能重复一个序列。
        # / 做除法并产生浮点数结果。
        # + 对数字做加法，对兼容的序列做拼接。
        return {'shots': shots, 'hits': hits, 'sunk': sunk,
                'accuracy': round(100 * hits / shots) if shots else 0,
                'score': hits * 10 + sunk * 50}
