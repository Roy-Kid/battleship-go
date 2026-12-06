"""第 5 课 · 学生练习 · 落空、命中和击沉

本节知识点
棋盘保存射击记录。有效射击可能落空、命中或击沉；已射过的格子不能再次计数。
按字典键读取射击结果。判断是否击沉时，要区分本次目标和射击前已经记录的格子。

运行前先想一想
向同一格连续射击两次。第二次请求应怎样影响射击记录和分数？

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 引号圈出文字，里面的字符组成字符串值。

纸上推演
    report = {"kind": "hit", "ship": "Scout"}
    report["kind"]
按键取值得到 "hit"。画面能从这个字段知道结果，无需直接修改棋盘的射击记录。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import Board
from teaching.lessons.day05.scene import show
from teaching.lesson import run


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class PracticeBoard(Board):
    # def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 像 {"kind": "miss", "ship": None} 这样的字典用键标出报告字段。in 检查某格是否在船身上；all(...) 检查所需的每个格子是否都已覆盖。
    def shot_result(self, target):
        # TODO A: 检查目标是否被船覆盖，空水面返回 miss。
        # Return {'kind': 'miss', 'ship': None} for water.
        # TODO B: 判断是否击沉时，把当前命中的格子也算进去。
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        # NotImplementedError 标出尚未完成的练习，消息提示需要补哪一步。
        raise NotImplementedError('TODO A: 检查目标是否被船覆盖，空水面返回 miss。')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 按 F5 时，show 接收学生实现；添加 --answer 则选用教师参考实现。
    run(show, PracticeBoard, Board)
