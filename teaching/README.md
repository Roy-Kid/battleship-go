# 海战实验室

十节面向初学者的 Python 课，每课两小时。从控制第一个舰船对象开始，逐步学习舰队组合、回合规则、联机和测试。

## 开始第一课

可以把整个教学目录单独发给学生。用 VS Code 打开此目录，安装推荐的 Python 和 Python Debugger 扩展，选择 Python 3.13 虚拟环境，然后在该环境的终端运行 `python -m pip install -e .`。在完整仓库中则运行 `python -m pip install -e ./teaching`。

打开 [playground/day01.py](playground/day01.py)，在起始坐标赋值行设断点，按 **F5**。修改 TODO 后保存，再次运行。参考答案使用「当前练习 · 教师答案」，命令行等效命令为 `python -m teaching.playground.day01 --answer`。

| 课次 | 主题 | 材料 |
|---|---|---|
| 1 | 变量与运算 | [填空](playground/day01.py) · [教学代码](lessons/day01/README.md) · [课件](slides/day01.html) · [讲稿](slides/day01_teacher.md) |
| 2 | 数据结构 | [填空](playground/day02.py) · [教学代码](lessons/day02/README.md) · [课件](slides/day02.html) · [讲稿](slides/day02_teacher.md) |
| 3 | 类与继承 | [填空](playground/day03.py) · [教学代码](lessons/day03/README.md) · [课件](slides/day03.html) · [讲稿](slides/day03_teacher.md) |
| 4 | 对象组合 | [填空](playground/day04.py) · [教学代码](lessons/day04/README.md) · [课件](slides/day04.html) · [讲稿](slides/day04_teacher.md) |
| 5 | 封装 | [填空](playground/day05.py) · [教学代码](lessons/day05/README.md) · [课件](slides/day05.html) · [讲稿](slides/day05_teacher.md) |
| 6 | 状态机 | [填空](playground/day06.py) · [教学代码](lessons/day06/README.md) · [课件](slides/day06.html) · [讲稿](slides/day06_teacher.md) |
| 7 | 算法 | [填空](playground/day07.py) · [教学代码](lessons/day07/README.md) · [课件](slides/day07.html) · [讲稿](slides/day07_teacher.md) |
| 8 | 序列化 | [填空](playground/day08.py) · [教学代码](lessons/day08/README.md) · [课件](slides/day08.html) · [讲稿](slides/day08_teacher.md) |
| 9 | 接口 | [填空](playground/day09.py) · [教学代码](lessons/day09/README.md) · [课件](slides/day09.html) · [讲稿](slides/day09_teacher.md) |
| 10 | 测试 | [填空](playground/day10.py) · [教学代码](lessons/day10/README.md) · [课件](slides/day10.html) · [讲稿](slides/day10_teacher.md) |

浏览器打开 HTML 即可放映。方向键翻页，N 查看讲稿，O 显示总览，F 切换全屏。

## 课程完整游戏

运行 `python -m teaching.game` 与电脑对局。用 1、2、3 选船，R 旋转，点击左侧棋盘部署，点击 Ready 锁定舰队，再在右侧棋盘选择目标。三艘船分别占 4、3、2 格。每次命中得 10 分，每击沉一艘再得 50 分，获胜再得 100 分。

联机时先运行 `python -m teaching.server`，两位玩家分别运行 `python -m teaching.game --connect 127.0.0.1 --name Alice`，第二位将名字改为 Bob。跨电脑时服务端加 `--host 0.0.0.0`，客户端填写服务端的实际地址。

在教学目录运行 `python -m unittest discover -s tests -v` 以检查规则和十课入口。双人活动见[第二周备课](week02.md)。

## 素材来源

海面使用 [Water+](https://ninjikin.itch.io/water)，舰船来自 [Sea Warfare](https://opengameart.org/content/sea-warfare-set-ships-and-more)。
