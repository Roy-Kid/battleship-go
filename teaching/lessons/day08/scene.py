"""第 8 课 · 课堂演示场景

本节知识点
Shot 保存发送者和目标。发送端把数据编码为 JSON 文本，接收端再从文本恢复数据。

运行前先想一想
跟踪 (3, 4) 从 Python 值变成消息再还原的过程：在哪里看到文本？在哪里取到整数？

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 点号从左侧对象上查找指定的属性或方法。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import json
import socket

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.network import receive_message


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def configure(parser):
    # 引号圈出文字，里面的字符组成字符串值。
    # 调用中的 名称=值 将这个值传给指定参数。
    parser.add_argument('--connect', metavar='HOST')
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    parser.add_argument('--port', type=int, default=65433)
    parser.add_argument('--name', default='Captain')
    parser.add_argument('--listen', action='store_true', help='receive another captain’s next shot')


def show(shot_type, args):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    signal = shot_type(args.name, 3, 4).to_json()
    shot = shot_type.from_json(signal)
    print(signal)
    # f 字符串会计算花括号中的表达式，把值嵌入文字。
    # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
    print(f'Coordinates: {(shot.x, shot.y)}')
    # if 先检查条件，结果为真时才执行下面缩进的代码块。
    if args.connect:
        # with 进入一个上下文，离开代码块时自动退出，发生异常时也会执行退出操作。
        # with 后的 as 把进入上下文时取得的值绑定给名字，供块内使用。
        with socket.create_connection((args.connect, args.port), timeout=30) as sock:
            with sock.makefile('rb') as stream:
                if args.listen:
                    # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
                    print('Listening for one shot…', flush=True)
                # 前面的条件都未命中时，执行 else 下面的代码块。
                else:
                    # + 对数字做加法，对兼容的序列做拼接。
                    # 字面量中的 \n 代表一个换行符，可以用来标记一行的结束。
                    sock.sendall((signal + '\n').encode('utf-8'))
                response = receive_message(stream)
                # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
                # == 比较两个值是否相等，结果为布尔值。
                if response['kind'] == 'error':
                    print(response['message'])
                else:
                    reply = shot_type.from_json(json.dumps(response))
                    print(f'{response["kind"]} from {response["name"]}: '
                          f'{(reply.x, reply.y)}')
