"""课堂游戏服务端

本节知识点
跟踪玩家命令如何抵达保存比赛状态的服务端，找出房间在哪里选择本局使用的规则。

本文件会用到的写法
- class 定义新类型，缩进在类下面的方法和属性都属于这个类。
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import socket
import socketserver
import threading
import uuid
# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from .fleet import decode_fleet, encode_fleet
from .network import send_message, receive_message


# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
# 点号从左侧对象上查找指定的属性或方法。
class GameServer(socketserver.ThreadingTCPServer):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
    allow_reuse_address = True
    daemon_threads = True

    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self, address):
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        # super() 用来找到继承的方法，调用时操作的仍是当前这个实例。
        super().__init__(address, Handler)
        self.match = self.match_type()
        self.lock = threading.Lock()
        self._sockets = set()
        self._closing = False

    def process_request(self, request, client_address):
        # with 进入一个上下文，离开代码块时自动退出，发生异常时也会执行退出操作。
        with self.lock:
            self._sockets.add(request)
        super().process_request(request, client_address)

    def shutdown_request(self, request):
        with self.lock:
            self._sockets.discard(request)
        super().shutdown_request(request)

    def server_close(self):
        super().server_close()
        with self.lock:
            self._closing = True
            # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
            for connection in self._sockets:
                # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
                try:
                    connection.shutdown(socket.SHUT_RDWR)
                # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
                except OSError:
                    # pass 是空语句，用于语法上必须有代码块、此处又无需执行动作的地方。
                    pass

    # @property 让调用方像读取属性一样取得计算结果，不需要圆括号。
    @property
    def player_names(self):
        with self.lock:
            # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
            return self.match.names


class Handler(socketserver.StreamRequestHandler):
    def snapshot(self, identity):
        state = self.server.match.view(identity)
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        # 引号圈出文字，里面的字符组成字符串值。
        state['fleet'] = encode_fleet(state['fleet'])
        return state

    def handle(self):
        identity = uuid.uuid4().hex
        joined = False
        # 直接写出的整数字面量表示 int，可用于格数、坐标等。
        self.request.settimeout(30)
        try:
            request = receive_message(self.rfile)
            with self.server.lock:
                try:
                    # if 先检查条件，结果为真时才执行下面缩进的代码块。
                    # or 只在左边为假值时才计算右边。
                    # != 在两个值不相等时得到 True。
                    if self.server._closing or request.get('action') != 'join':
                        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
                        raise ValueError('Join the room first.')
                    self.server.match.join(identity, request.get('name'))
                    joined = True
                    # 字典保存键和值的对应关系，冒号把一个键和它的值分开。
                    response = {'state': self.snapshot(identity)}
                except ValueError as error:
                    response = {'error': str(error), 'fatal': True}
            send_message(self.wfile, response)
            # not 将后面表达式的真假取反。
            if not joined:
                return
            # while 在每轮开始前检查条件，条件为真时继续循环。
            while True:
                request = receive_message(self.rfile)
                with self.server.lock:
                    match = self.server.match
                    error = ''
                    try:
                        action = request.get('action')
                        # == 比较两个值是否相等，结果为布尔值。
                        if action == 'ready':
                            # 调用中的 名称=值 将这个值传给指定参数。
                            match.ready(identity, decode_fleet(request.get('fleet'), ship_types=self.server.ship_types))
                        # 前面的分支没有命中时，elif 才检查下一个条件。
                        elif action == 'attack':
                            match.attack(identity, request.get('x'), request.get('y'))
                        elif action == 'rematch':
                            match.rematch(identity)
                        elif action != 'state':
                            raise ValueError('Unknown action.')
                    except ValueError as exc:
                        error = str(exc)
                    response = {'state': self.snapshot(identity), 'error': error}
                send_message(self.wfile, response)
        # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
        except (OSError, ValueError, ConnectionError):
            pass  # Connection ended; finally notifies the other player.
        # 无论前面的操作成功还是抛出异常，最终都会执行 finally 进行清理。
        finally:
            if joined:
                with self.server.lock:
                    self.server.match.leave(identity)
                    if not self.server.match.names:
                        self.server.match = self.server.match_type()
