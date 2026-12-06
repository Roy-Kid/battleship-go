"""第 2 课 · 学生练习 · 部署第一支舰队

本节知识点
坐标标出一个格子，船知道自己的形状，棋盘判断整艘船能否放下。
从 position 开始，先用 * 展开坐标，再创建 Cruiser 实例，最后将实例交给 place。看清每一对圆括号对应哪一次调用。

运行前先想一想
一艘长三格的巡洋舰从 (3, 2) 开始。画出旋转前后它占据的格子。

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 调用中的 名称=值 将这个值传给指定参数。

纸上推演
    cell = (2, 3)
    cruiser = Cruiser(*cell)
星号把 2 传给 x、把 3 传给 y。创建这艘船之后，还要把它部署到棋盘。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import Board
from teaching.ship import Cruiser, Scout
from teaching.lessons.day02.solution import StartingBoard
from teaching.lesson import run
from teaching.lessons.day02.scene import show


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class PracticeBoard(Board):
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self):
        # 点号从左侧对象上查找指定的属性或方法。
        # super() 用来找到继承的方法，调用时操作的仍是当前这个实例。
        super().__init__()
        # TODO A: 修改起始格子。
        # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        position = (2, 3)
        # TODO B: 创建纵向的巡洋舰。
        # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
        # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
        # 从内向外读：*position 展开为两个参数，vertical=False 指定朝向。创建出来的 Cruiser 对象成为 place 的参数。
        self.place(Cruiser(*position, vertical=False))
        # TODO C: 创建侦察舰并调用 self.place 部署它。


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 按 F5 时，show 接收学生实现；添加 --answer 则选用教师参考实现。
    run(show, PracticeBoard, StartingBoard)
