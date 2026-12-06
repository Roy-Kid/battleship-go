"""第 6 课 · 课堂演示场景

本节知识点
比赛有当前阶段和当前玩家。同一个动作能否执行、执行后轮到谁，都取决于原来的状态。

运行前先想一想
只有一方准备好时是什么阶段？双方就绪后，跟踪第一发有效射击如何交出回合。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.ship import Carrier, Cruiser, Scout


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def show(match_type, args):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    match = match_type()
    # 点号从左侧对象上查找指定的属性或方法。
    # 引号圈出文字，里面的字符组成字符串值。
    match.join('a', 'Alice')
    match.join('b', 'Bob')
    # 方括号创建列表。列表保留插入顺序，也允许增删元素。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    fleet = [Carrier(0, 0), Cruiser(0, 1), Scout(0, 2)]
    match.ready('a', fleet)
    waiting = match.phase
    match.ready('b', fleet)
    # 读推导式时先看 for 从哪里取值，再看 if 筛选哪些值，最后看开头生成什么。
    targets = [cell for ship in fleet for cell in ship.cells()]
    # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
    # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
    match.attack('a', *targets[0])
    next_turn = match.turn
    # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
    # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
    # enumerate 同时给出序号和元素，序号默认从零开始。
    # 方括号中的冒号选取一个切片，不包含终止位置。
    for index, cell in enumerate(targets[1:]):
        match.attack('b', index, 9)
        match.attack('a', *cell)
    state = match.view('a')
    # f 字符串会计算花括号中的表达式，把值嵌入文字。
    print(f'{waiting} → {next_turn} → {state["phase"]} → {state["me"]["score"]} points')

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def draw(lab):
        lab.shots(state['shots'])
        lab.panel(f'One ready: {waiting}', f'After first shot: {next_turn}',
                  f'Final phase: {state["phase"]}', f'Score: {state["me"]["score"]}')

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 调用中的 名称=值 将这个值传给指定参数。
    Lab('State machines', 'Two ready fleets start a battle. A valid shot ends the turn.').run(
        draw, smoke=args.smoke
    )
