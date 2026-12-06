"""可交互的课程游戏

本节知识点
跟踪一次点击如何从事件处理方法传入会话，再看下一帧根据什么状态绘制结果。

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import argparse
import time

import pygame

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board_view import BoardView, GOLD, HIT, INK, MINT
from teaching.board import Board
from teaching.network import Connection
from teaching.session import LocalSession
from teaching.ship import FLEET
from teaching.window import Window

# 赋值先计算等号右边，再把结果绑定到左边的目标。
# 直接写出的整数字面量表示 int，可用于格数、坐标等。
CELL = 36
# 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
# 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
LEFT, RIGHT, TOP = 60, 560, 145


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Game:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self, session):
        # 点号从左侧对象上查找指定的属性或方法。
        self.session = session
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        # 引号圈出文字，里面的字符组成字符串值。
        self.window = Window((1000, 700), 'Battleship Lab — teaching edition')
        self.screen = self.window.screen
        self.font = self.window.font(18)
        self.small = self.window.font(14)
        self.title = self.window.font(28)
        # 调用中的 名称=值 将这个值传给指定参数。
        # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
        self.grid = BoardView(self.window, CELL, labels=True, shade=True)
        self.placement = Board()
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        self.preview = FLEET['Carrier'](0, 0)
        self.round = 1
        self.notice = ''
        self.notice_until = 0
        # 字典保存键和值的对应关系，冒号把一个键和它的值分开。
        self.buttons = {
            'random': pygame.Rect(60, 550, 165, 40),
            'clear': pygame.Rect(240, 550, 165, 40),
            'ready': pygame.Rect(560, 550, 180, 40),
            'rematch': pygame.Rect(560, 550, 250, 40),
        }

    # 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
    # 参数列表里单独的 * 表示后面的参数必须按名字传入。
    def run(self, *, smoke=False):
        # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
        def frame(events):
            self.session.tick()
            # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
            for event in events:
                # if 先检查条件，结果为真时才执行下面缩进的代码块。
                # not 将后面表达式的真假取反。
                if not self.session.fatal:
                    self.handle(event, self.session.state)
            self.draw(self.session.state)

        # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
        try:
            # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
            self.window.run(frame, smoke=smoke)
        # 无论前面的操作成功还是抛出异常，最终都会执行 finally 进行清理。
        finally:
            self.session.close()

    def sync_round(self, state):
        # and 只在左边为真值时才计算右边。
        # != 在两个值不相等时得到 True。
        if state and self.round != state['round']:
            self.round = state['round']
            self.placement = Board()
            self.preview = FLEET['Carrier'](0, 0)
            self.notice = ''

    def editable(self, state):
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        # == 比较两个值是否相等，结果为布尔值。
        # not in 在集合或序列中找不到该值时得到 True。
        return (state and state['phase'] == 'placement' and not state['me']['ready']
                and 'ready' not in self.session.pending and not self.session.fatal)

    def handle(self, event, state):
        self.sync_round(state)
        if event.type == pygame.KEYDOWN and self.editable(state):
            if event.key == pygame.K_r:
                self.preview.rotate()
            # in 判断元素是否属于集合或序列；对于字典，它检查键。
            if event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                # 减号从左边的值中减去右边的值。
                ship_type = list(FLEET.values())[event.key - pygame.K_1]
                self.preview = ship_type(0, 0, self.preview.vertical)
        # or 只在左边为假值时才计算右边。
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1 or not state:
            return
        if self.editable(state):
            self.place_at(event.pos)
        # 前面的分支没有命中时，elif 才检查下一个条件。
        elif state['phase'] == 'battle' and state['my_turn']:
            target = self.grid.cell_at(event.pos, (RIGHT, TOP))
            # is not 判断两个引用是否指向不同的对象。
            # None 表示这里没有值，与数字零和空字符串有区别。
            if target is not None:
                # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
                self.session.attack(*target)
        elif state['phase'] == 'finished' and self.buttons['rematch'].collidepoint(event.pos):
            if not self.waiting_rematch(state):
                self.session.rematch()

    def place_at(self, position):
        if self.buttons['random'].collidepoint(position):
            self.placement = Board.random_fleet()
        elif self.buttons['clear'].collidepoint(position):
            self.placement = Board()
        elif self.buttons['ready'].collidepoint(position):
            if self.placement.complete:
                self.session.ready(self.placement.ships)
            # 前面的条件都未命中时，执行 else 下面的代码块。
            else:
                self.show_notice('Place all three ships first.')
        else:
            cell = self.grid.cell_at(position, (LEFT, TOP))
            if cell is not None:
                self.preview.move_to(*cell)
                if self.placement.place(self.preview):
                    # 读推导式时先看 for 从哪里取值，再看 if 筛选哪些值，最后看开头生成什么。
                    placed = {placed_ship.name for placed_ship in self.placement.ships}
                    # iter 创建迭代器，next 取出下一项；迭代位置会保留到下次调用。
                    # 生成器表达式在使用者需要时才逐个产生值。
                    next_type = next((ship_type for name, ship_type in FLEET.items()
                                      if name not in placed), None)
                    if next_type is not None:
                        self.preview = next_type(0, 0, self.preview.vertical)
                else:
                    self.show_notice('Cannot place here. Try a cell inside the board with room.')

    def show_notice(self, message):
        self.notice = message
        # + 对数字做加法，对兼容的序列做拼接。
        self.notice_until = time.monotonic() + 3

    def draw(self, state):
        self.sync_round(state)
        self.screen.fill((9, 28, 42))
        self.text('BATTLESHIP / LAB', 60, 24, GOLD, self.title)
        self.text('YOUR FLEET', LEFT, 106)
        self.text('TARGET WATERS', RIGHT, 106)
        self.grid.draw((LEFT, TOP))
        self.grid.draw((RIGHT, TOP))
        ships = self.placement.ships
        if state and state['me']['ready']:
            ships = state['fleet']
        for ship in ships:
            self.grid.ship((LEFT, TOP), ship.x, ship.y, ship.length, ship.vertical, width=ship.width)
        if state:
            self.grid.shots((LEFT, TOP), state['incoming'])
            self.grid.shots((RIGHT, TOP), state['shots'])
            self.draw_status(state)
        else:
            self.text('Connecting...', 60, 70, GOLD)
        if self.editable(state):
            self.draw_placement()
        if self.session.error:
            # 方括号中的冒号选取一个切片，不包含终止位置。
            self.text(self.session.error[:100], 60, 655, (255, 155, 130), self.small)
        # < 和 > 比较大小，加上等号表示包含边界值。
        elif time.monotonic() < self.notice_until:
            self.text(self.notice, 60, 655, (255, 155, 130), self.small)
        self.text('ESC: exit', 850, 30, face=self.small)

    def draw_status(self, state):
        phase = state['phase']
        # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
        statuses = {
            'lobby': 'Waiting for another player...',
            'placement': 'Place ships, then press Ready.',
            'battle': 'YOUR TURN — fire on the right.' if state['my_turn'] else 'Enemy turn...',
            'finished': 'YOU WIN!' if state['won'] else 'Enemy wins. Try again!',
            'disconnected': 'Opponent left. Close and reconnect.',
        }
        status = statuses[phase]
        if phase == 'placement' and (state['me']['ready'] or 'ready' in self.session.pending):
            status = 'Fleet locked. Waiting for opponent...'
        self.text(status, 60, 70, GOLD)
        me = state['me']
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        self.text(f"Score {me['score']}   Hits {me['hits']}/{me['shots']}   Accuracy {me['accuracy']}%",
                  60, 520, face=self.small)
        enemy = state['enemy']
        if enemy:
            self.text(f"Ships left: you {len(FLEET) - enemy['sunk']} / enemy {len(FLEET) - me['sunk']}"
                      f"   Wins {me['wins']} : {enemy['wins']}", RIGHT, 520, face=self.small)
        if phase == 'finished':
            self.draw_button('rematch', 'Waiting...' if self.waiting_rematch(state) else 'Play again')
            self.text(f"Rematch votes: {state['rematch_votes']}/2", RIGHT, 610, face=self.small)
        if not self.editable(state):
            # enumerate 同时给出序号和元素，序号默认从零开始。
            # 单个值前的负号会改变它的符号。
            for i, line in enumerate(state['log'][-3:]):
                # 两个操作数之间的 * 用于乘法，也能重复一个序列。
                self.text(line, 60, 565 + i * 24, face=self.small)

    def waiting_rematch(self, state):
        return state.get('voted_rematch', False) or 'rematch' in self.session.pending

    def draw_placement(self):
        cell = self.grid.cell_at(pygame.mouse.get_pos(), (LEFT, TOP))
        if cell is not None:
            ship = FLEET[self.preview.name](*cell, self.preview.vertical)
            color = MINT if self.placement.can_place(ship) else HIT
            for target in ship.cells():
                self.grid.outline((LEFT, TOP), target, color)
        self.text(f'1 / 2 / 3: ship    R: rotate    Selected: {self.preview.name}', 60, 610, face=self.small)
        # 方括号创建列表。列表保留插入顺序，也允许增删元素。
        for key, label in [('random', 'Random fleet'), ('clear', 'Clear'), ('ready', 'Ready')]:
            self.draw_button(key, label)

    def draw_button(self, key, label):
        box = self.buttons[key]
        pygame.draw.rect(self.screen, (39, 85, 105), box, border_radius=6)
        self.text(label, box.x + 12, box.y + 10)

    def text(self, value, x, y, color=INK, face=None):
        font = face or self.font
        self.screen.blit(font.render(str(value), True, color), (x, y))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--connect', metavar='HOST')
    parser.add_argument('--port', type=int, default=65432)
    parser.add_argument('--name', default='Captain')
    parser.add_argument('--smoke', action='store_true', help='render one frame and exit')
    args = parser.parse_args()
    try:
        session = (Connection(args.connect, args.port, args.name)
                   if args.connect else LocalSession(args.name))
    # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
    except ValueError as error:
        parser.error(str(error))
    game = Game(session)
    game.run(smoke=args.smoke)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
