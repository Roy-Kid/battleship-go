"""第 10 课 · 重现重复射击导致的计数错误

本节知识点
回归测试重复相同的操作，把实际计数与游戏规则规定的计数进行比较。

运行前先想一想
一次射击成功，重复射击抛出异常。如果先加一再请求棋盘处理，两次操作后计数是多少？

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import Board


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class ShotCounter:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self, board):
        # 赋值先计算等号右边，再把结果绑定到左边的目标。
        # 点号从左侧对象上查找指定的属性或方法。
        self.board = board
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        self.count = 0

    def shoot(self, x, y):
        # 练习 B — 把计数更新移到 receive_shot 成功返回之后。
        # 复合赋值用目标的旧值与右侧运算，再将结果存回目标。
        # + 对数字做加法，对兼容的序列做拼接。
        self.count += 1
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        self.board.receive_shot(x, y)


def main():
    counter = ShotCounter(Board())
    counter.shoot(4, 1)
    # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
    try:
        counter.shoot(4, 1)
    # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
    except ValueError:
        # 引号圈出文字，里面的字符组成字符串值。
        print('Board rejected the repeat.')
    expected = 1
    # f 字符串会计算花括号中的表达式，把值嵌入文字。
    print(f'Expected counter: {expected}. Actual counter: {counter.count}.')
    # assert 检查预测结果，条件为假会抛出 AssertionError，可附带文字解释失败原因。
    # == 比较两个值是否相等，结果为布尔值。
    assert counter.count == expected, 'The display counted a rejected shot.'
    print('PASS: the repeat leaves the count alone.')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
