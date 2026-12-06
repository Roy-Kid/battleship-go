"""比赛阶段与回合

本节知识点
跟踪两位玩家从加入到完成部署的过程，找出允许第一发射击的状态变化。

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 引号圈出文字，里面的字符组成字符串值。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import Board


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Player:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self, name):
        # 赋值先计算等号右边，再把结果绑定到左边的目标。
        # 点号从左侧对象上查找指定的属性或方法。
        self.name = name
        # None 表示这里没有值，与数字零和空字符串有区别。
        self.board = None
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        self.wins = 0

    # @property 让调用方像读取属性一样取得计算结果，不需要圆括号。
    @property
    def ready(self):
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        # is not 判断两个引用是否指向不同的对象。
        return self.board is not None

    def summary(self, target, won):
        # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
        # and 只在左边为真值时才计算右边。
        stats = target.board.statistics() if target and target.ready else Board().statistics()
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        if won:
            # 复合赋值用目标的旧值与右侧运算，再将结果存回目标。
            # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
            # + 对数字做加法，对兼容的序列做拼接。
            stats['score'] += 100
        # 字典保存键和值的对应关系，冒号把一个键和它的值分开。
        # 字典中的 **映射 会把其中的键值对展开到新字典，重复键采用后面的值。
        return {'name': self.name, 'ready': self.ready, 'wins': self.wins, **stats}


class Match:
    def __init__(self):
        self._players = {}
        self.phase = 'lobby'
        self.turn = None
        self.winner = None
        self.round = 1
        # 方括号创建列表。列表保留插入顺序，也允许增删元素。
        self._log = []
        self._votes = set()

    @property
    def names(self):
        # 生成器表达式在使用者需要时才逐个产生值。
        return tuple(player.name for player in self._players.values())

    def join(self, identity, name):
        # or 只在左边为假值时才计算右边。
        # < 和 > 比较大小，加上等号表示包含边界值。
        # != 在两个值不相等时得到 True。
        # in 判断元素是否属于集合或序列；对于字典，它检查键。
        if len(self._players) >= 2 or self.phase != 'lobby' or identity in self._players:
            # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
            raise ValueError('Room is full. Wait for both players to leave.')
        # not 将后面表达式的真假取反。
        if not isinstance(name, str) or not name.strip() or len(name) > 16:
            raise ValueError('Name must contain 1 to 16 characters.')
        # any 遇到第一个真值就停止，没有匹配项时返回 False。
        # == 比较两个值是否相等，结果为布尔值。
        if any(player.name == name for player in self._players.values()):
            raise ValueError('This name is already in use.')
        self._players[identity] = Player(name)
        if len(self._players) == 2:
            self.phase = 'placement'

    def ready(self, identity, fleet):
        player = self._players.get(identity)
        # is 判断两个引用是否指向同一个对象。
        if player is None or self.phase != 'placement' or player.ready:
            raise ValueError('Fleet is already locked or placement is unavailable.')
        board = Board()
        seen = set()
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for ship in fleet:
            if ship.name in seen or not board.place(ship):
                raise ValueError('Duplicate, overlapping or out-of-bounds ship.')
            seen.add(ship.name)
        if not board.complete:
            raise ValueError('Place all three ships first.')
        player.board = board
        # all 检查是否每项都满足条件，遇到第一个假值就停止。
        if all(player.ready for player in self._players.values()):
            self.phase = 'battle'
            # 减号从左边的值中减去右边的值。
            # % 求余数；用正的棋盘尺寸取余可以让位置循环回到范围内。
            self.turn = list(self._players)[(self.round - 1) % 2]
            self._log = ['Battle started.']

    def attack(self, identity, x, y):
        if self.phase != 'battle' or self.turn != identity:
            raise ValueError('Wait for your turn.')
        enemy_id = self.next_player(identity)
        target = self._players[enemy_id].board
        result = target.receive_shot(x, y)
        name = self._players[identity].name
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        self._log.append(f"{name}: {chr(65 + x)}{y + 1} — {result['kind']}")
        # 方括号中的冒号选取一个切片，不包含终止位置。
        # 单个值前的负号会改变它的符号。
        self._log = self._log[-4:]
        if target.defeated:
            # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
            # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
            self.phase, self.winner, self.turn = 'finished', identity, None
            self._players[identity].wins += 1
        # 前面的条件都未命中时，执行 else 下面的代码块。
        else:
            self.turn = enemy_id
        return result

    def previous_targets(self, identity):
        enemy = self._players.get(self.next_player(identity))
        return enemy.board.targeted_cells if enemy and enemy.ready else set()

    def rematch(self, identity):
        # not in 在集合或序列中找不到该值时得到 True。
        if identity not in self._players or self.phase != 'finished':
            raise ValueError('Finish the current battle first.')
        self._votes.add(identity)
        if len(self._votes) == 2:
            for player in self._players.values():
                player.board = None
            self.round += 1
            self.phase, self.winner, self.turn = 'placement', None, None
            self._votes.clear()
            self._log = []

    def leave(self, identity):
        if identity in self._players:
            # del 删除选定的名字绑定或容器元素。
            del self._players[identity]
            self.phase, self.turn = 'disconnected', None

    def view(self, identity):
        me = self._players[identity]
        enemy_id = self.next_player(identity)
        enemy = self._players.get(enemy_id)
        won = self.winner == identity
        return {
            'phase': self.phase,
            'round': self.round,
            'my_turn': self.turn == identity,
            'won': won,
            'me': me.summary(enemy, won),
            'enemy': enemy.summary(me, self.winner == enemy_id) if enemy else None,
            'fleet': me.board.ships if me.ready else (),
            'shots': enemy.board.shot_report() if enemy and enemy.ready else [],
            'incoming': me.board.shot_report() if me.ready else [],
            'log': self._log.copy(),
            'rematch_votes': len(self._votes),
            'voted_rematch': identity in self._votes,
        }

    @property
    def player_ids(self):
        return tuple(self._players)

    def next_player(self, identity):
        for other in self.player_ids:
            if other != identity:
                return other
        return None
