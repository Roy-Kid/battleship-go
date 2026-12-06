"""第 7 课 · 从候选列表排除已尝试的格子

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
from teaching.board import SIZE
from teaching.opponent import ComputerOpponent


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 点号从左侧对象上查找指定的属性或方法。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    cpu = ComputerOpponent(random.Random(7))
    # 练习 B — 把试过的目标改为 (9, 9)，找到新的标记。
    # 花括号中直接列出元素会创建集合，相同的值只保留一次。
    # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
    tried = {(0, 0)}
    # None 表示这里没有值，与数字零和空字符串有区别。
    last = None

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def pick(key):
        # nonlocal 使赋值更新外层函数中已有的变量绑定。
        nonlocal last
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # and 只在左边为真值时才计算右边。
        # == 比较两个值是否相等，结果为布尔值。
        # < 和 > 比较大小，加上等号表示包含边界值。
        # 两个操作数之间的 * 用于乘法，也能重复一个序列。
        if key == 'space' and len(tried) < SIZE * SIZE:
            last = cpu.choose_target(tried)
            tried.add(last)

    def draw(lab):
        # 读推导式时先看 for 从哪里取值，再看 if 筛选哪些值，最后看开头生成什么。
        # 字典保存键和值的对应关系，冒号把一个键和它的值分开。
        # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
        lab.shots([(x, y, {'kind': 'miss'}) for x, y in tried])
        # is not 判断两个引用是否指向不同的对象。
        if last is not None:
            # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
            lab.outline(*last)
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        # 减号从左边的值中减去右边的值。
        lab.panel('Search the grid for untried cells', f'Tried: {len(tried)}',
                  f'Last pick: {last}', f'Candidates remaining: {SIZE * SIZE - len(tried)}')

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 调用中的 名称=值 将这个值传给指定参数。
    Lab('Cross off tried cells', 'Press Space repeatedly and watch the remaining count.').run(draw, key=pick)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
