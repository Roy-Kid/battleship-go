"""客户端连接

本节知识点
跟踪发出的命令和返回的结果怎样在游戏与连接对象之间传递。

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 点号从左侧对象上查找指定的属性或方法。
- 调用中的 名称=值 将这个值传给指定参数。
- True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
- 引号圈出文字，里面的字符组成字符串值。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import json
import queue
import socket
import threading

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from .fleet import decode_fleet, encode_fleet

# 赋值先计算等号右边，再把结果绑定到左边的目标。
# 直接写出的整数字面量表示 int，可用于格数、坐标等。
MAX_MESSAGE = 65536


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def send_message(stream, data):
    # + 对数字做加法，对兼容的序列做拼接。
    # 引号前加 b 创建字节串，网络流传输的是字节。
    # 字面量中的 \n 代表一个换行符，可以用来标记一行的结束。
    encoded = json.dumps(data, ensure_ascii=False).encode('utf-8') + b'\n'
    # if 先检查条件，结果为真时才执行下面缩进的代码块。
    # < 和 > 比较大小，加上等号表示包含边界值。
    if len(encoded) > MAX_MESSAGE:
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        raise ValueError('Message too large.')
    stream.write(encoded)
    stream.flush()


def receive_message(stream):
    line = stream.readline(MAX_MESSAGE + 1)
    # not 将后面表达式的真假取反。
    if not line:
        raise ConnectionError('Connection closed.')
    # or 只在左边为假值时才计算右边。
    if len(line) > MAX_MESSAGE or not line.endswith(b'\n'):
        raise ValueError('Invalid message length.')
    value = json.loads(line)
    if not isinstance(value, dict):
        raise ValueError('Expected a JSON object.')
    # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
    return value


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Connection:
    """Remote session. The game thread applies incoming snapshots in tick()."""

    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self, host, port, name):
        # None 表示这里没有值，与数字零和空字符串有区别。
        self.state = None
        self.error = ''
        self.fatal = False
        self.pending = set()
        self.commands = queue.Queue(maxsize=8)
        self.responses = queue.Queue()
        self.stop = threading.Event()
        self.socket = None
        # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
        self.thread = threading.Thread(target=self._run, args=(host, port, name), daemon=True)
        self.thread.start()

    def ready(self, fleet):
        return self._submit('ready', fleet=encode_fleet(fleet))

    def attack(self, x, y):
        return self._submit('attack', x=x, y=y)

    def rematch(self):
        return self._submit('rematch')

    # 定义中的 **名称 把额外的关键字参数收进字典。
    def _submit(self, action, **data):
        if self.fatal or self.pending:
            return False
        self.error = ''
        self.pending.add(action)
        # 字典保存键和值的对应关系，冒号把一个键和它的值分开。
        # 字典中的 **映射 会把其中的键值对展开到新字典，重复键采用后面的值。
        self.commands.put_nowait({'action': action, **data})
        return True

    def tick(self):
        # while 在每轮开始前检查条件，条件为真时继续循环。
        while True:
            # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
            try:
                # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
                action, response = self.responses.get_nowait()
            # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
            except queue.Empty:
                return
            self.pending.discard(action)
            # in 判断元素是否属于集合或序列；对于字典，它检查键。
            if 'state' in response:
                # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
                self.state = response['state']
            # != 在两个值不相等时得到 True。
            if action != 'state' or response.get('error'):
                self.error = response.get('error', '')
            if response.get('fatal'):
                self.fatal = True
                self.pending.clear()

    def _run(self, host, port, name):
        try:
            # with 进入一个上下文，离开代码块时自动退出，发生异常时也会执行退出操作。
            # with 后的 as 把进入上下文时取得的值绑定给名字，供块内使用。
            with socket.create_connection((host, port), timeout=5) as sock:
                self.socket = sock
                with sock.makefile('rwb') as stream:
                    command = {'action': 'join', 'name': name}
                    while not self.stop.is_set():
                        send_message(stream, command)
                        response = receive_message(stream)
                        if 'state' in response:
                            state = response['state']
                            state['fleet'] = decode_fleet(state['fleet'], ship_types=self.ship_types)
                        self.responses.put((command['action'], response))
                        if response.get('fatal'):
                            # break 立即退出当前所在的最内层循环。
                            break
                        try:
                            # 带小数点的数字字面量表示浮点数。
                            command = self.commands.get(timeout=0.15)
                        except queue.Empty:
                            command = {'action': 'state'}
        except (OSError, ValueError) as error:
            if not self.stop.is_set():
                # f 字符串会计算花括号中的表达式，把值嵌入文字。
                self.responses.put(('', {'error': f'Disconnected: {error}', 'fatal': True}))

    def close(self):
        self.stop.set()
        if self.socket:
            try:
                self.socket.shutdown(socket.SHUT_RDWR)
            except OSError:
                # pass 是空语句，用于语法上必须有代码块、此处又无需执行动作的地方。
                pass
