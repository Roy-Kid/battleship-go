"""绘制课堂实验

本节知识点
跟踪鼠标点击如何从窗口像素转换为棋盘格子，再找出接收列号与行号的回调。

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 点号从左侧对象上查找指定的属性或方法。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 引号圈出文字，里面的字符组成字符串值。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import pygame

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board_view import BoardView, GOLD, INK, MINT
from teaching.window import Window

# 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
# 直接写出的整数字面量表示 int，可用于格数、坐标等。
LEFT, TOP, CELL = 60, 110, 40


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Lab:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    # 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
    # 参数列表里单独的 * 表示后面的参数必须按名字传入。
    def __init__(self, title, controls, *, fps=30):
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        # 调用中的 名称=值 将这个值传给指定参数。
        self.window = Window((1000, 650), f'Battleship Lab | {title}', fps=fps)
        self.screen = self.window.screen
        self.grid = BoardView(self.window, CELL)
        self.font = self.window.font(17)
        self.title = self.window.font(25)
        self.heading = title
        self.controls = controls

    # None 表示这里没有值，与数字零和空字符串有区别。
    # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
    def run(self, draw, *, click=None, key=None, smoke=False):
        # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
        def frame(events):
            # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
            for event in events:
                # if 先检查条件，结果为真时才执行下面缩进的代码块。
                # and 只在左边为真值时才计算右边。
                # == 比较两个值是否相等，结果为布尔值。
                if event.type == pygame.KEYDOWN and key:
                    key(pygame.key.name(event.key))
                # 前面的分支没有命中时，elif 才检查下一个条件。
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and click:
                    cell = self.grid.cell_at(event.pos, (LEFT, TOP))
                    # is not 判断两个引用是否指向不同的对象。
                    if cell is not None:
                        # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
                        click(*cell)
            self.screen.fill((9, 28, 42))
            self.text(self.heading, LEFT, 30, GOLD, self.title)
            self.text(self.controls, LEFT, 598)
            self.grid.draw((LEFT, TOP))
            draw(self)

        # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
        self.window.run(frame, smoke=smoke)

    def text(self, line, x, y, color=INK, font=None):
        # or 只在左边为假值时才计算右边。
        self.screen.blit((font or self.font).render(str(line), True, color), (x, y))

    # 参数名前的 * 把额外的位置参数收集为元组。
    def panel(self, *lines):
        # enumerate 同时给出序号和元素，序号默认从零开始。
        for i, line in enumerate(lines):
            # + 对数字做加法，对兼容的序列做拼接。
            # 两个操作数之间的 * 用于乘法，也能重复一个序列。
            # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
            self.text(line, 510, 116 + i * 34, GOLD if i == 0 else INK)

    def outline(self, x, y, color=GOLD):
        self.grid.outline((LEFT, TOP), (x, y), color)

    def ship(self, ship, *, selected=False):
        self.grid.ship((LEFT, TOP), ship.x, ship.y, ship.length, ship.vertical, width=ship.width)
        for x, y in ship.cells():
            self.outline(x, y, GOLD if selected else MINT)

    def shots(self, report):
        self.grid.shots((LEFT, TOP), report)
