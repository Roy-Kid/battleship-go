"""第 1 课 · 课堂演示场景

本节知识点
对象会在两帧之间记住自己的位置、大小和角度。

运行前先想一想
想象两艘朝向相同的船，只旋转其中一艘。哪个对象的角度应该改变？

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import pygame

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.window import Window


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class ShipScene:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self, ship_type):
        # 赋值先计算等号右边，再把结果绑定到左边的目标。
        # 点号从左侧对象上查找指定的属性或方法。
        self.ship_type = ship_type
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        self.ship = ship_type()
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        # 引号圈出文字，里面的字符组成字符串值。
        self.window = Window((640, 500), 'Day 1 · Ship controls')
        self.sea = pygame.transform.scale(self.window.image('sea.png'), self.window.screen.get_size())
        self.sprite = self.window.image('ship.png')
        self.font = self.window.font(16)
        self.notice = 'Arrow keys: move  |  R: rotate  |  Space: reset'

    def key_down(self, key):
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # == 比较两个值是否相等，结果为布尔值。
        if key == pygame.K_SPACE:
            self.ship = self.ship_type()
        # 前面的分支没有命中时，elif 才检查下一个条件。
        elif key == pygame.K_r:
            # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
            try:
                self.ship.rotate()
            # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
            except NotImplementedError as task:
                self.notice = str(task)
        # in 判断元素是否属于集合或序列；对于字典，它检查键。
        elif key in (pygame.K_LEFT, pygame.K_RIGHT):
            # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
            # 单个值前的负号会改变它的符号。
            self.ship.move(10 if key == pygame.K_RIGHT else -10, 0)
        elif key in (pygame.K_UP, pygame.K_DOWN):
            self.ship.move(0, 10 if key == pygame.K_DOWN else -10)

    def frame(self, events):
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for event in events:
            if event.type == pygame.KEYDOWN:
                self.key_down(event.key)
        ship = self.ship
        screen = self.window.screen
        screen.blit(self.sea, (0, 0))
        scaled = pygame.transform.scale(self.sprite, (ship.width, ship.height))
        rotated = pygame.transform.rotate(scaled, ship.angle)
        # 调用中的 名称=值 将这个值传给指定参数。
        screen.blit(rotated, rotated.get_rect(center=(ship.x, ship.y)))
        # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
        screen.blit(self.font.render(self.notice, True, 'white'), (20, 20))
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        state = f'x = {ship.x}, y = {ship.y}, angle = {ship.angle}'
        screen.blit(self.font.render(state, True, 'white'), (20, 45))


def show(ship_type, args):
    scene = ShipScene(ship_type)
    scene.window.run(scene.frame, smoke=args.smoke)
