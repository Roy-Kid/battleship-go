"""把射击命令编码成 JSON。"""
from teaching.lessons.day08.solution import Shot


def main():
    # 练习 A — 把目标从 (4, 1) 改为 (6, 2)。
    shot = Shot('Scout', 4, 1)
    signal = shot.to_json()
    print('Shot:', shot)
    print('Radio: ', signal)
    print('Text type:', type(signal).__name__)


if __name__ == '__main__':
    main()
