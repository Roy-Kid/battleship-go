"""第 2 课 · 从不同容器访问同一艘船

本节知识点
坐标标出一个格子，船知道自己的形状，棋盘判断整艘船能否放下。

运行前先想一想
一艘长三格的巡洋舰从 (3, 2) 开始。画出旋转前后它占据的格子。

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.ship import Cruiser, Scout


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    position = (2, 3)
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
    scout = Scout(*position)
    # 方括号创建列表。列表保留插入顺序，也允许增删元素。
    fleet = [scout, Cruiser(5, 6)]
    # 读推导式时先看 for 从哪里取值，再看 if 筛选哪些值，最后看开头生成什么。
    # 点号从左侧对象上查找指定的属性或方法。
    by_name = {ship.name: ship for ship in fleet}
    # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
    # 引号圈出文字，里面的字符组成字符串值。
    by_name['Scout'].move_to(4, 3)
    print('Position:', (scout.x, scout.y))
    print('Fleet:', [ship.name for ship in fleet])
    occupied = {cell for ship in fleet for cell in ship.cells()}
    print('Occupied:', sorted(occupied))
