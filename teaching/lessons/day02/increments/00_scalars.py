"""第 2 课 · 分别用两个数和一个元组记录坐标

本节知识点
坐标标出一个格子，船知道自己的形状，棋盘判断整艘船能否放下。

运行前先想一想
一艘长三格的巡洋舰从 (3, 2) 开始。画出旋转前后它占据的格子。

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.ship import Scout


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    scout = Scout(2, 3)

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def draw(lab):
        # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
        # 点号从左侧对象上查找指定的属性或方法。
        col, row = scout.x, scout.y
        lab.outline(col, row, (255, 255, 255))
        # 引号圈出文字，里面的字符组成字符串值。
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        lab.panel('Separate values', f'col = {col}', f'row = {row}',
                  f'The highlighted cell is ({col}, {row}).')

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 调用中的 名称=值 将这个值传给指定参数。
    Lab('00 Separate column and row', 'Click a cell and watch both numbers.', fps=60).run(draw, click=scout.move_to)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
