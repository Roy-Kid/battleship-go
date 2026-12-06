"""第 10 课 · 把对射击结果的预测写成断言

本节知识点
回归测试重复相同的操作，把实际计数与游戏规则规定的计数进行比较。

运行前先想一想
一次射击成功，重复射击抛出异常。如果先加一再请求棋盘处理，两次操作后计数是多少？
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import Board
from teaching.ship import Scout


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    board = Board()
    # 点号从左侧对象上查找指定的属性或方法。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    board.place(Scout(4, 1))
    first = board.receive_shot(4, 1)
    # 练习 A — 先把预期的 hit 改为 sunk，阅读断言错误。
    # 引号圈出文字，里面的字符组成字符串值。
    expected = 'hit'
    # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
    actual = first['kind']
    # f 字符串会计算花括号中的表达式，把值嵌入文字。
    print(f'Expected {expected}; board reported {actual}.')
    # assert 检查预测结果，条件为假会抛出 AssertionError，可附带文字解释失败原因。
    # == 比较两个值是否相等，结果为布尔值。
    assert actual == expected
    print('PASS: first shot')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
