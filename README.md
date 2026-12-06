# 海战 Battleship Go

两位玩家在 20 × 20 的棋盘上部署各自的五艘舰船。English 是主分支，Chinese 提供中文课程。

| 内容 | 入口 |
|---|---|
| 成品游戏 | [客户端和服务端](battleship_go/) |
| HTML 课件和讲稿 | [课件目录](teaching/slides/) |
| 教师演示代码 | [分课示例](teaching/lessons/) |
| 学生填空 | [每日练习](teaching/playground/) |

## 在 VS Code 中调试

打开仓库根目录，安装工作区推荐的 Python 和 Python Debugger 扩展。创建 Python 3.13 虚拟环境，在 VS Code 中选中该解释器，用这个环境的终端安装：

```sh
python -m pip install -e . -e ./teaching
```

打开 [第一课练习](teaching/playground/day01.py)，点击起始坐标赋值行左侧设置断点，按 **F5**。调试下拉菜单可切换到「当前练习 · 教师答案」。十课的目标与操作见[课程索引](teaching/README.md)。

## 运行成品游戏

选择「本地双人对局」并按 F5，同时打开服务端和两个客户端。使用不同的玩家名连接，拖动舰船部署，点击旋转按钮调整方向，锁定后在敌方棋盘上射击。双方同意后可以重新开局。

命令行运行 `python -m battleship_go.server`，在服务端窗口点击 Start，再分别运行两次 `python -m battleship_go`。默认地址为 `127.0.0.1:65432`。局域网对局在服务端加 `--host 0.0.0.0`，客户端输入服务端的局域网地址。

运行成品测试：`python -m unittest discover -s tests -v`。

## 素材来源

海面使用 [Water+](https://ninjikin.itch.io/water)，舰船来自 [Sea Warfare](https://opengameart.org/content/sea-warfare-set-ships-and-more)。
