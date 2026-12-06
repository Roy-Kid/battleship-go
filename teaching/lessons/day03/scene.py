"""第 3 课 · 课堂演示场景

本节知识点
类定义一类对象的行为。同一个方法可以服务于两艘船，每艘船仍然保有自己的属性。

运行前先想一想
跟踪 scout.rotate()：此时 self 指向谁？另一艘船会保持哪个方向？

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab, LEFT, TOP


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def show(work, args):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
    ship_type, cruiser_type = work
    # 引号圈出文字，里面的字符组成字符串值。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    scout = ship_type('Scout', 2, 4, 1, 2)
    cruiser = cruiser_type(6, 2)
    # 点号从左侧对象上查找指定的属性或方法。
    scout.rotate()

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def draw(lab):
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
        for ship in (scout, cruiser):
            # 调用中的 名称=值 将这个值传给指定参数。
            lab.grid.ship((LEFT, TOP), ship.x, ship.y, ship.length, ship.vertical,
                          width=ship.width)
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        lab.panel(f'{scout.name}: {scout.vertical}', f'{cruiser.name}: {cruiser.vertical}')

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    Lab('Classes and objects', 'Rotate one instance and compare their directions.').run(
        draw, smoke=args.smoke
    )
