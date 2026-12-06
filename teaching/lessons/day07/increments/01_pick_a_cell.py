"""第 7 课 · 从候选列表中随机选择目标

本节知识点
电脑先找出允许射击的格子，再从中挑选一个目标。

运行前先想一想
在一个两行两列的棋盘上，已有三个格子被射过，还剩几个候选目标？

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 引号圈出文字，里面的字符组成字符串值。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import random
# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 点号从左侧对象上查找指定的属性或方法。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    rng = random.Random(7)
    # 练习 A — 把列表中的 (4, 4) 换成 (8, 2)。
    # 方括号创建列表。列表保留插入顺序，也允许增删元素。
    # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
    choices = [(0, 0), (2, 3), (4, 4)]
    target = rng.choice(choices)

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def pick(key):
        # nonlocal 使赋值更新外层函数中已有的变量绑定。
        nonlocal target
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # == 比较两个值是否相等，结果为布尔值。
        if key == 'space':
            target = rng.choice(choices)

    def draw(lab):
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for cell in choices:
            # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
            lab.outline(*cell)
        # 字典保存键和值的对应关系，冒号把一个键和它的值分开。
        lab.shots([(*target, {'kind': 'sunk'})])
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        lab.panel('Choose one candidate', f'Choices: {choices}', f'Computer picked {target}')

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 调用中的 名称=值 将这个值传给指定参数。
    Lab('Pick a target', 'Press Space a few times. Every pick comes from the list.').run(draw, key=pick)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
