"""本地对局会话

本节知识点
跟踪一条玩家命令如何传入 Match，观察何时允许电脑行动。

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 带小数点的数字字面量表示浮点数。
- None 表示这里没有值，与数字零和空字符串有区别。
- 赋值先计算等号右边，再把结果绑定到左边的目标。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import time

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import Board
from teaching.match import Match
from teaching.opponent import ComputerOpponent


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class LocalSession:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    # 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
    # 参数列表里单独的 * 表示后面的参数必须按名字传入。
    def __init__(self, name, opponent=None, *, delay=0.55):
        # 点号从左侧对象上查找指定的属性或方法。
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        self.match = Match()
        # 引号圈出文字，里面的字符组成字符串值。
        self.match.join('you', name)
        # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
        # != 在两个值不相等时得到 True。
        self.match.join('cpu', 'Computer' if name != 'Computer' else 'Practice opponent')
        self.match.ready('cpu', Board.random_fleet().ships)
        # is 判断两个引用是否指向同一个对象。
        self.opponent = ComputerOpponent() if opponent is None else opponent
        self.delay = delay
        self.error = ''
        # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
        self.fatal = False
        self.pending = set()
        self.due = None

    # @property 让调用方像读取属性一样取得计算结果，不需要圆括号。
    @property
    def state(self):
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        return self.match.view('you')

    def ready(self, fleet):
        return self._apply(self.match.ready, 'you', fleet)

    def attack(self, x, y):
        return self._apply(self.match.attack, 'you', x, y)

    def rematch(self):
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        if self._apply(self.match.rematch, 'you'):
            self.match.rematch('cpu')
            self.match.ready('cpu', Board.random_fleet().ships)
            return True
        return False

    # 参数名前的 * 把额外的位置参数收集为元组。
    def _apply(self, action, *args):
        # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
        try:
            # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
            action(*args)
        # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
        except ValueError as error:
            self.error = str(error)
            return False
        self.error = ''
        return True

    def tick(self):
        # or 只在左边为假值时才计算右边。
        if self.match.phase != 'battle' or self.match.turn != 'cpu':
            self.due = None
            return
        now = time.monotonic()
        if self.due is None:
            # + 对数字做加法，对兼容的序列做拼接。
            self.due = now + self.delay
        # < 和 > 比较大小，加上等号表示包含边界值。
        if now >= self.due:
            target = self.opponent.choose_target(self.match.previous_targets('cpu'))
            self.match.attack('cpu', *target)
            self.due = None

    def close(self):
        # pass 是空语句，用于语法上必须有代码块、此处又无需执行动作的地方。
        pass
