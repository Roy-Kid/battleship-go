"""第 8 课 · 参考实现

本节知识点
Shot 保存发送者和目标。发送端把数据编码为 JSON 文本，接收端再从文本恢复数据。

运行前先想一想
跟踪 (3, 4) 从 Python 值变成消息再还原的过程：在哪里看到文本？在哪里取到整数？

本文件会用到的写法
- 引号圈出文字，里面的字符组成字符串值。
- 点号从左侧对象上查找指定的属性或方法。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from dataclasses import dataclass
# import 加载模块，随后用模块名和点号访问其中的工具。
import json


# @dataclass 根据声明的字段生成 __init__ 等方法。
@dataclass
# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Shot:
    # 名称后冒号所写的注解说明预期类型，不会自动转换赋给它的值。
    name: str
    x: int
    y: int

    # def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    def message(self):
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        # 字典保存键和值的对应关系，冒号把一个键和它的值分开。
        return {'action': 'attack', 'name': self.name, 'x': self.x, 'y': self.y}

    def to_json(self):
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        return json.dumps(self.message())

    # @classmethod 把接收调用的类传给 cls；cls(...) 创建该类的实例。
    @classmethod
    def from_json(cls, signal):
        # 赋值先计算等号右边，再把结果绑定到左边的目标。
        message = json.loads(signal)
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        # 以 Alice 的消息为例，cls 收到名字和两个整数坐标，共三个参数。返回的是新建的 Shot 实例。
        return cls(message['name'], message['x'], message['y'])
