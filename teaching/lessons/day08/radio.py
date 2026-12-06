"""第 8 课 · 向同伴转发射击消息

本节知识点
Shot 保存发送者和目标。发送端把数据编码为 JSON 文本，接收端再从文本恢复数据。

运行前先想一想
跟踪 (3, 4) 从 Python 值变成消息再还原的过程：在哪里看到文本？在哪里取到整数？

本文件会用到的写法
- class 定义新类型，缩进在类下面的方法和属性都属于这个类。
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 引号圈出文字，里面的字符组成字符串值。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import argparse
import socketserver
import threading


# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.network import receive_message, send_message


# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
# 点号从左侧对象上查找指定的属性或方法。
class RadioRoom(socketserver.ThreadingTCPServer):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
    allow_reuse_address = True
    daemon_threads = True

    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self, address):
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        # super() 用来找到继承的方法，调用时操作的仍是当前这个实例。
        super().__init__(address, RadioHandler)
        self.members = set()
        self.lock = threading.Lock()

    def relay(self, command, sender):
        # with 进入一个上下文，离开代码块时自动退出，发生异常时也会执行退出操作。
        with self.lock:
            # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
            for receiver in list(self.members):
                # 字典保存键和值的对应关系，冒号把一个键和它的值分开。
                # 字典中的 **映射 会把其中的键值对展开到新字典，重复键采用后面的值。
                # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
                # is 判断两个引用是否指向同一个对象。
                message = {'kind': 'ack' if receiver is sender else 'signal', **command}
                # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
                try:
                    send_message(receiver, message)
                # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
                except OSError:
                    self.members.discard(receiver)


class RadioHandler(socketserver.StreamRequestHandler):
    def handle(self):
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        self.request.settimeout(300)
        with self.server.lock:
            self.server.members.add(self.wfile)
        try:
            # while 在每轮开始前检查条件，条件为真时继续循环。
            while True:
                command = receive_message(self.rfile)
                # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
                # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
                name, x, y = command.get('name'), command.get('x'), command.get('y')
                # if 先检查条件，结果为真时才执行下面缩进的代码块。
                # or 只在左边为假值时才计算右边。
                # != 在两个值不相等时得到 True。
                # not 将后面表达式的真假取反。
                # is not 判断两个引用是否指向不同的对象。
                # and 只在左边为真值时才计算右边。
                # 连续比较要求每一对相邻值都满足写出的比较关系。
                # < 和 > 比较大小，加上等号表示包含边界值。
                if (command.get('action') != 'attack' or not isinstance(name, str)
                        or type(x) is not int or type(y) is not int
                        or not (0 <= x < 10 and 0 <= y < 10)):
                    with self.server.lock:
                        send_message(self.wfile, {'kind': 'error', 'message': 'Send a name and a cell from 0 to 9.'})
                    # continue 跳过本轮剩余代码，进入下一轮循环。
                    continue
                # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
                # 方括号中的冒号选取一个切片，不包含终止位置。
                self.server.relay({'name': name[:16], 'action': 'attack', 'x': x, 'y': y}, self.wfile)
        except (OSError, ValueError):
            # pass 是空语句，用于语法上必须有代码块、此处又无需执行动作的地方。
            pass
        # 无论前面的操作成功还是抛出异常，最终都会执行 finally 进行清理。
        finally:
            with self.server.lock:
                self.server.members.discard(self.wfile)


def main():
    # 调用中的 名称=值 将这个值传给指定参数。
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65433)
    args = parser.parse_args()
    # with 后的 as 把进入上下文时取得的值绑定给名字，供块内使用。
    with RadioRoom((args.host, args.port)) as server:
        host, port = server.server_address
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        print(f'Radio room at {host}:{port}', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
