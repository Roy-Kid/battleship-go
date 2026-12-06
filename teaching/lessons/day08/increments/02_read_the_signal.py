"""解码收到的目标坐标。"""
from teaching.lessons.day08.solution import Shot


def main():
    # 练习 B — 保留双引号，把消息里的 6 改为 8。
    signal = '{"action": "attack", "name": "Scout", "x": 6, "y": 2}'
    shot = Shot.from_json(signal)
    target = (shot.x, shot.y)
    print('Received:', signal)
    print('Decoded target:', target)
    print('Decoded x type:', type(shot.x).__name__)


if __name__ == '__main__':
    main()
