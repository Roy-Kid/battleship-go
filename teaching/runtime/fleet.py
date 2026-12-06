"""舰队的编码与解码

本节知识点
比较舰船对象和实际传输的字段，预测记录缺少有效坐标时会发生什么。

本文件会用到的写法
- 引号圈出文字，里面的字符组成字符串值。
- 点号从左侧对象上查找指定的属性或方法。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- None 表示这里没有值，与数字零和空字符串有区别。
"""

# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def encode_fleet(ships):
    # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
    # 读推导式时先看 for 从哪里取值，再看 if 筛选哪些值，最后看开头生成什么。
    # 字典保存键和值的对应关系，冒号把一个键和它的值分开。
    return [{'name': ship.name, 'x': ship.x, 'y': ship.y, 'vertical': ship.vertical}
            for ship in ships]


# 参数列表里单独的 * 表示后面的参数必须按名字传入。
def decode_fleet(records, *, ship_types):
    # if 先检查条件，结果为真时才执行下面缩进的代码块。
    # not 将后面表达式的真假取反。
    if not isinstance(records, list):
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        raise ValueError('Expected a list of ships.')
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 方括号创建列表。列表保留插入顺序，也允许增删元素。
    ships = []
    # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
    for record in records:
        # or 只在左边为假值时才计算右边。
        if not isinstance(record, dict) or not isinstance(record.get('name'), str):
            raise ValueError('Expected a named ship.')
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        ship_type = ship_types.get(record['name'])
        # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
        # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
        x, y, vertical = record.get('x'), record.get('y'), record.get('vertical')
        # is 判断两个引用是否指向同一个对象。
        # is not 判断两个引用是否指向不同的对象。
        if ship_type is None or type(x) is not int or type(y) is not int or type(vertical) is not bool:
            raise ValueError('Invalid ship record.')
        ships.append(ship_type(x, y, vertical))
    return tuple(ships)
