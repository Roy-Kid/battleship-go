"""第 7 课 · 学生练习 · 选择未射击的格子

本节知识点
电脑先找出允许射击的格子，再从中挑选一个目标。
在纸上跟踪行、列两层循环。用集合回答“射过了吗”，用列表保存可供随机选择的候选格子。

运行前先想一想
在一个两行两列的棋盘上，已有三个格子被射过，还剩几个候选目标？

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 引号圈出文字，里面的字符组成字符串值。

纸上推演
    tried = {(0, 0), (0, 1), (1, 0)}
    (1, 1) not in tried
结果是 True。在两行两列的棋盘中，(1, 1) 是唯一还可选择的目标。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import SIZE
from teaching.lessons.day07.scene import show
from teaching.lesson import run
from teaching.opponent import ComputerOpponent


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class PracticeOpponent(ComputerOpponent):
    # def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # range(SIZE) 不包含 SIZE。两层循环能配出 (x, y)，not in 能排除已尝试的格子。先将合法坐标加入列表，再从中选择。
    def choose_target(self, tried):
        # TODO A: 遍历整个棋盘，只收集不在 tried 里的坐标。
        # TODO B: 用 self.rng.choice 选择一个候选目标。
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        # NotImplementedError 标出尚未完成的练习，消息提示需要补哪一步。
        raise NotImplementedError('TODO A: 遍历整个棋盘，只收集不在 tried 里的坐标。')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 按 F5 时，show 接收学生实现；添加 --answer 则选用教师参考实现。
    run(show, PracticeOpponent, ComputerOpponent)
