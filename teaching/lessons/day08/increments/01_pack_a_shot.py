"""把射击命令编码成 JSON。"""
import json


def main():
    # 练习 A — 把目标从 (4, 1) 改为 (6, 2)。
    command = {'action': 'attack', 'x': 4, 'y': 1}
    signal = json.dumps(command)
    print('Python:', command)
    print('Radio: ', signal)
    print('Text type:', type(signal).__name__)


if __name__ == '__main__':
    main()
