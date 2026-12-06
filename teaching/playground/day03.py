"""第 3 课 · 学生练习 · 独立实例与继承

本节知识点
类定义一类对象的行为。同一个方法可以服务于两艘船，每艘船仍然保有自己的属性。
跟踪参数 name 怎样成为实例属性。子类调用 super() 时，留意执行父类方法的仍是哪一个实例。

运行前先想一想
跟踪 scout.rotate()：此时 self 指向谁？另一艘船会保持哪个方向？

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 引号圈出文字，里面的字符组成字符串值。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。

纸上推演
    first = Ship('Scout', 2, 3, 1, 2)
    second = Ship('Scout', 2, 3, 1, 2)
完成 TODO A 后，两艘船的起点相同，却是两个独立实例。只让 first 旋转，预测 second.vertical 的值。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lessons.day03.scene import show
from teaching.lesson import run
# as 为导入的对象取一个本地名字，两个名称指向同一个对象。
from teaching import ship as solution


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Ship:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    # 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
    def __init__(self, name, x, y, width, length, vertical=False):
        # TODO A: 在 self 上保存名称、坐标、宽度、长度和朝向。
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        # NotImplementedError 标出尚未完成的练习，消息提示需要补哪一步。
        raise NotImplementedError('TODO A: 在 self 上保存名称、坐标、宽度、长度和朝向。')

    # 布尔运算 not 把 True 变成 False，把 False 变成 True。哪一个属性保存着当前这艘船的朝向？
    def rotate(self):
        # TODO B: 在 rotate 中切换 self.vertical。
        raise NotImplementedError('TODO B: 在 rotate 中切换 self.vertical。')


# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
# Cruiser 继承 Ship 的 rotate。调用 cruiser.rotate() 时，self 指向这艘巡洋舰。
class Cruiser(Ship):
    def __init__(self, x, y, vertical=False):
        # TODO C: 用 super() 初始化宽一格、长三格的 Cruiser。
        raise NotImplementedError('TODO C: 用 super() 初始化宽一格、长三格的 Cruiser。')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 点号从左侧对象上查找指定的属性或方法。
    # 按 F5 时，show 接收学生实现；添加 --answer 则选用教师参考实现。
    run(show, (Ship, Cruiser), (solution.Ship, solution.Cruiser))
