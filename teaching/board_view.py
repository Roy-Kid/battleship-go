"""绘制棋盘

本节知识点
跟踪一个格子如何换算成屏幕像素，再反过来看一次点击怎样对应到格子。

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import pygame

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import SIZE

# 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
# 直接写出的整数字面量表示 int，可用于格数、坐标等。
INK, GOLD = (229, 242, 239), (250, 195, 88)
HIT, MISS, MINT = (244, 104, 88), (175, 208, 219), (100, 224, 164)


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class BoardView:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    # 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
    # 参数列表里单独的 * 表示后面的参数必须按名字传入。
    def __init__(self, window, cell, *, labels=False, shade=False):
        # 点号从左侧对象上查找指定的属性或方法。
        self.screen = window.screen
        self.cell = cell
        # 两个操作数之间的 * 用于乘法，也能重复一个序列。
        self.span = SIZE * cell
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        self.font = window.font(14)
        # 引号圈出文字，里面的字符组成字符串值。
        self.sprite = window.image('ship.png')
        self.water = pygame.transform.scale(window.image('sea.png'), (self.span, self.span))
        self.labels = labels
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        if shade:
            tint = pygame.Surface((self.span, self.span), pygame.SRCALPHA)
            tint.fill((4, 24, 38, 135))
            self.water.blit(tint, (0, 0))

    def cell_at(self, position, origin):
        x, y = position
        left, top = origin
        # 减号从左边的值中减去右边的值。
        # // 是向下取整除法，商取不大于它的最大整数。
        col, row = (x - left) // self.cell, (y - top) // self.cell
        # and 只在左边为真值时才计算右边。
        # 连续比较要求每一对相邻值都满足写出的比较关系。
        # < 和 > 比较大小，加上等号表示包含边界值。
        if 0 <= col < SIZE and 0 <= row < SIZE:
            # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
            return col, row
        # None 表示这里没有值，与数字零和空字符串有区别。
        return None

    def draw(self, origin):
        left, top = origin
        self.screen.blit(self.water, origin)
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        # range 依次给出整数，不包含终止值；range(3) 给出 0、1、2。
        for i in range(SIZE):
            # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
            # + 对数字做加法，对兼容的序列做拼接。
            col, row = (chr(65 + i), str(i + 1)) if self.labels else (str(i), str(i))
            step = i * self.cell
            self.screen.blit(self.font.render(col, True, INK), (left + step + self.cell // 3, top - 25))
            self.screen.blit(self.font.render(row, True, INK), (left - 27, top + step + 10))
        line = (71, 113, 129) if self.labels else (125, 170, 190)
        for i in range(SIZE + 1):
            step = i * self.cell
            pygame.draw.line(self.screen, line,
                             (left + step, top), (left + step, top + self.span))
            pygame.draw.line(self.screen, line,
                             (left, top + step), (left + self.span, top + step))

    def outline(self, origin, cell, color=GOLD, *, inset=2, width=3):
        col, row = cell
        if 0 <= col < SIZE and 0 <= row < SIZE:
            left, top = origin
            size = self.cell - 2 * inset
            pygame.draw.rect(self.screen, color,
                             (left + col * self.cell + inset, top + row * self.cell + inset, size, size),
                             width)

    def ship(self, origin, x, y, length, vertical, *, width=1):
        margin = self.cell // 8
        size = (self.cell * width - margin * 2, self.cell * length - margin * 2)
        image = pygame.transform.scale(self.sprite, size)
        # not 将后面表达式的真假取反。
        if not vertical:
            image = pygame.transform.rotate(image, 90)
        left, top = origin
        self.screen.blit(image, (left + x * self.cell + margin, top + y * self.cell + margin))

    def shots(self, origin, report):
        left, top = origin
        for x, y, shot in report:
            cx = left + x * self.cell + self.cell // 2
            cy = top + y * self.cell + self.cell // 2
            # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
            kind = shot['kind']
            # == 比较两个值是否相等，结果为布尔值。
            if kind == 'miss':
                pygame.draw.circle(self.screen, MISS, (cx, cy), 4)
            # 前面的条件都未命中时，执行 else 下面的代码块。
            else:
                color = GOLD if kind == 'sunk' else HIT
                pygame.draw.circle(self.screen, color, (cx, cy), 9)
                pygame.draw.line(self.screen, INK, (cx - 4, cy - 4), (cx + 4, cy + 4), 2)
                pygame.draw.line(self.screen, INK, (cx - 4, cy + 4), (cx + 4, cy - 4), 2)
