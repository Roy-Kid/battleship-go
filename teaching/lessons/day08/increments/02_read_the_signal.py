"""解码收到的目标坐标。"""
import json


def main():
    # 练习 B — 保留双引号，把消息里的 6 改为 8。
    signal = '{"action": "attack", "x": 6, "y": 2}'
    command = json.loads(signal)
    target = (command['x'], command['y'])
    print('Received:', signal)
    print('Decoded target:', target)
    print('Decoded x type:', type(command['x']).__name__)


if __name__ == '__main__':
    main()
