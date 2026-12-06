"""第 1 课 · 学生练习 · 舰船的位置与旋转

本节知识点
对象会在两帧之间记住自己的位置、大小和角度。
把 __init__ 看作建船时的初始化步骤，把 rotate 看作之后可反复下达的命令。留意局部名字 x 与实例属性 self.x 的区别。

运行前先想一想
想象两艘朝向相同的船，只旋转其中一艘。哪个对象的角度应该改变？

本文件会用到的写法
- 开头三引号中的多行文字是模块讲义。代码行前的 # 表示注释；运行时会跳过这些文字。
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 点号从左侧对象上查找指定的属性或方法。
- 引号圈出文字，里面的字符组成字符串值。

纸上推演
    ship = ShipSprite(2, 3)
    ship.move(1, 0)
此时 ship.x 为 3，ship.y 仍为 3。换成旋转命令会改变哪个属性？
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lessons.day01.solution import ShipSprite
from teaching.lesson import run
from teaching.lessons.day01.scene import show


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class PracticeShip(ShipSprite):
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self):
        # TODO A: 修改起始位置。
        # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        # 解包后 x 为 200，y 为 180。如果将这两个数对调，船会从哪里出现？
        x, y = 200, 180
        # TODO B: 修改舰船尺寸。
        # super() 用来找到继承的方法，调用时操作的仍是当前这个实例。
        # 调用中的 名称=值 将这个值传给指定参数。
        # width=60 按名字传入宽度。单步进入父类初始化方法，看看数值存到了哪个对象的 self.width 上。
        super().__init__(x, y, width=60, height=120)

    # 局部变量 angle 只属于这次调用，self.angle 则保存在接收命令的船上。下次按 R 时会读到哪个值？
    # += 把右侧的增量加到当前值上并存回去。例如 fuel += 2 会让 5 变为 7。
    def rotate(self):
        # TODO C: 将这艘船的角度增加 90 度。
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        # NotImplementedError 标出尚未完成的练习，消息提示需要补哪一步。
        raise NotImplementedError('TODO C: self.angle += 90')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 按 F5 时，show 接收学生实现；添加 --answer 则选用教师参考实现。
    run(show, PracticeShip, ShipSprite)
