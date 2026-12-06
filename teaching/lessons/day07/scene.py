"""第 7 课 · 课堂演示场景

本节知识点
电脑先找出允许射击的格子，再从中挑选一个目标。

运行前先想一想
在一个两行两列的棋盘上，已有三个格子被射过，还剩几个候选目标？

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import random

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.game import Game
from teaching.session import LocalSession


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def show(opponent_type, args):
    # 点号从左侧对象上查找指定的属性或方法。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    opponent = opponent_type(random.Random(7))
    tried = set()
    # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
    # 循环变量 _ 仍然会收到每个值；这个名字提示读者这里只关心重复次数。
    # range 依次给出整数，不包含终止值；range(3) 给出 0、1、2。
    for _ in range(3):
        cell = opponent.choose_target(tried)
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        # 引号圈出文字，里面的字符组成字符串值。
        print(f'Target: {cell}')
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # in 判断元素是否属于集合或序列；对于字典，它检查键。
        if cell in tried:
            print('A target repeated. Check the candidate list.')
            # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
            return
        tried.add(cell)
    # 调用中的 名称=值 将这个值传给指定参数。
    Game(LocalSession('Captain', opponent)).run(smoke=args.smoke)
