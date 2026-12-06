"""第 4 课 · 学生练习 · 部署与重叠检查

本节知识点
Board 持有多艘船。部署时要检查整艘船的每一个格子，包括船尾。
区分坐标 (x, y) 与一批坐标组成的集合。用 in 判断某格是否已占用，再结合边界检查作出布尔判断。

运行前先想一想
横向侦察舰需要两格。在编号 0 到 9 的棋盘上，船头放在第 9 列能放下吗？

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 引号圈出文字，里面的字符组成字符串值。

纸上推演
    occupied = {(4, 1), (5, 1)}
    (5, 1) in occupied
结果是 True。如果另一艘船从 (5, 1) 开始，它们会重叠吗？
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import Board
from teaching.lessons.day04.scene import show
from teaching.lesson import run


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class PracticeBoard(Board):
    # def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 用 for 遍历格子，用 x, y 解包坐标，用 in 判断某格是否已被占用。集合可以保存不重复的坐标。移动前要从检查范围里排除哪艘船？
    def can_place(self, ship):
        # TODO A: 在 can_place 中收集其他船占用的格子。
        # TODO B: 逐格检查边界和重叠。
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        # NotImplementedError 标出尚未完成的练习，消息提示需要补哪一步。
        raise NotImplementedError('TODO A: 在 can_place 中收集其他船占用的格子。')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 按 F5 时，show 接收学生实现；添加 --answer 则选用教师参考实现。
    run(show, PracticeBoard, Board)
