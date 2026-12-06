"""第 3 课 · 从坐标创建侦察舰对象

本节知识点
类定义一类对象的行为。同一个方法可以服务于两艘船，每艘船仍然保有自己的属性。

运行前先想一想
跟踪 scout.rotate()：此时 self 指向谁？另一艘船会保持哪个方向？

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 点号从左侧对象上查找指定的属性或方法。
- 引号圈出文字，里面的字符组成字符串值。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.ship import Scout


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 练习 A — 把起始坐标从 (4, 1) 改为 (2, 3)。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    scout = Scout(4, 1)

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def draw(lab):
        # 调用中的 名称=值 将这个值传给指定参数。
        # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
        lab.ship(scout, selected=True)
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
        lab.panel('One Ship object', f'Name: {scout.name}', f'Start: {(scout.x, scout.y)}',
                  f'Cells: {scout.cells()}')

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    Lab('Make a Scout', 'Change the starting coordinates. Save and run again.').run(draw)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
