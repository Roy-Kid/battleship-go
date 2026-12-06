"""第 10 课 · 在双人演示前检验游戏规则

本节知识点
回归测试重复相同的操作，把实际计数与游戏规则规定的计数进行比较。

运行前先想一想
一次射击成功，重复射击抛出异常。如果先加一再请求棋盘处理，两次操作后计数是多少？
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import unittest

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import Board
from teaching.match import Match
from teaching.ship import Scout, Carrier, Cruiser


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def scout_board():
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    board = Board()
    # 点号从左侧对象上查找指定的属性或方法。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    board.place(Scout(4, 1))
    # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
    return board


def fleet_records():
    board = scout_board()
    board.place(Carrier(0, 0))
    board.place(Cruiser(0, 2))
    return board.ships


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class GameChecks(unittest.TestCase):
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    def test_second_new_hit_sinks_scout(self):
        board = scout_board()
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        # 引号圈出文字，里面的字符组成字符串值。
        self.assertEqual(board.receive_shot(4, 1)['kind'], 'hit')
        self.assertEqual(board.receive_shot(5, 1)['kind'], 'sunk')

    def test_repeated_shot_preserves_count(self):
        board = scout_board()
        board.receive_shot(4, 1)
        # with 进入一个上下文，离开代码块时自动退出，发生异常时也会执行退出操作。
        with self.assertRaises(ValueError):
            board.receive_shot(4, 1)
        self.assertEqual(board.statistics()['shots'], 1)

    def test_victory_and_rematch(self):
        match = Match()
        match.join('gold', 'Gold')
        match.join('blue', 'Blue')
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
        for player in ('gold', 'blue'):
            match.ready(player, fleet_records())
        # 方括号创建列表。列表保留插入顺序，也允许增删元素。
        targets = [(0, 0), (1, 0), (2, 0), (3, 0),
                   (0, 2), (1, 2), (2, 2), (4, 1), (5, 1)]
        # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
        # enumerate 同时给出序号和元素，序号默认从零开始。
        for index, (x, y) in enumerate(targets):
            match.attack('gold', x, y)
            # if 先检查条件，结果为真时才执行下面缩进的代码块。
            # != 在两个值不相等时得到 True。
            if match.phase != 'finished':
                match.attack('blue', index, 9)
        self.assertEqual(match.phase, 'finished')
        # READ C — This checks the score shown to the winning player.
        self.assertEqual(match.view('gold')['me']['score'], 340)
        match.rematch('gold')
        self.assertEqual(match.phase, 'finished')
        match.rematch('blue')
        self.assertEqual(match.phase, 'placement')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    unittest.main()
