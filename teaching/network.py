"""客户端连接

本节知识点
跟踪发出的命令和返回的结果怎样在游戏与连接对象之间传递。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
# as 为导入的对象取一个本地名字，两个名称指向同一个对象。
from teaching.runtime.network import (
    Connection as RemoteConnection,
    receive_message as receive_message,
    send_message as send_message,
)
from teaching.ship import FLEET


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class Connection(RemoteConnection):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    ship_types = FLEET
