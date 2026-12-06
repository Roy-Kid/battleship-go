"""第 8 课 · 和同学交换 JSON 射击消息

本节知识点
Shot 保存发送者和目标。发送端把数据编码为 JSON 文本，接收端再从文本恢复数据。

运行前先想一想
跟踪 (3, 4) 从 Python 值变成消息再还原的过程：在哪里看到文本？在哪里取到整数？

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 点号从左侧对象上查找指定的属性或方法。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import argparse


import socket
import threading

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lessons.day08.solution import Shot
from teaching.network import receive_message, send_message


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Radio:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self, host, port):
        # 调用中的 名称=值 将这个值传给指定参数。
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        self.socket = socket.create_connection((host, port), timeout=5)
        # None 表示这里没有值，与数字零和空字符串有区别。
        self.socket.settimeout(None)
        # 引号圈出文字，里面的字符组成字符串值。
        self.stream = self.socket.makefile('rwb')

    # __enter__ 提供进入 with 块时使用的值，__exit__ 在离开时释放资源。
    def __enter__(self):
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        return self

    # 参数名前的 * 把额外的位置参数收集为元组。
    def __exit__(self, *exc):
        # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
        try:
            self.socket.shutdown(socket.SHUT_RDWR)
        # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
        except OSError:
            # pass 是空语句，用于语法上必须有代码块、此处又无需执行动作的地方。
            pass
        self.stream.close()
        self.socket.close()

    def send(self, shot):
        send_message(self.stream, shot.message())

    def listen(self, handle_message):
        # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
        def read():
            try:
                # while 在每轮开始前检查条件，条件为真时继续循环。
                # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
                while True:
                    handle_message(receive_message(self.stream))
            except (OSError, ValueError):
                pass

        threading.Thread(target=read, daemon=True).start()

    def reply(self):
        return receive_message(self.stream)


def show(message):
    # if 先检查条件，结果为真时才执行下面缩进的代码块。
    # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
    # == 比较两个值是否相等，结果为布尔值。
    if message['kind'] == 'error':
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        print(f"Radio error: {message['message']}", flush=True)
    # 前面的条件都未命中时，执行 else 下面的代码块。
    else:
        # 字面量中的 \n 代表一个换行符，可以用来标记一行的结束。
        print(f"\n{message['kind'].upper()} {message['name']}: {(message['x'], message['y'])}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=65433)
    parser.add_argument('--name', default='Scout')
    parser.add_argument('--once', nargs=2, type=int, metavar=('X', 'Y'))
    args = parser.parse_args()
    try:
        # with 进入一个上下文，离开代码块时自动退出，发生异常时也会执行退出操作。
        # with 后的 as 把进入上下文时取得的值绑定给名字，供块内使用。
        with Radio(args.host, args.port) as radio:
            # is not 判断两个引用是否指向不同的对象。
            if args.once is not None:
                # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
                radio.send(Shot(args.name, *args.once))
                while True:
                    reply = radio.reply()
                    # in 判断元素是否属于集合或序列；对于字典，它检查键。
                    if reply['kind'] in ('ack', 'error'):
                        show(reply)
                        return
            # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
            radio.listen(show)
            print('Type two coordinates like 4 1, or q to quit.')
            # 练习 C — 把首次发送的坐标改为 (6, 2)。
            radio.send(Shot(args.name, 4, 1))
            while True:
                line = input('Radio> ').strip()
                if line.lower() == 'q':
                    # break 立即退出当前所在的最内层循环。
                    break
                try:
                    # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
                    x, y = map(int, line.split())
                except ValueError:
                    print('Type exactly two whole numbers, separated by a space.')
                else:
                    radio.send(Shot(args.name, x, y))
    except (EOFError, KeyboardInterrupt):
        pass
    except OSError as error:
        parser.exit(1, f'Radio unavailable: {error}\n')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
