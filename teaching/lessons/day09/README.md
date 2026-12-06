# 第 9 课 · 接口

通过本地会话和远程会话下达相同命令。两种会话都提供 ready 和 attack。本地会话直接调用比赛对象，远程会话将命令发送到服务端。

打开 [day09.py](../../playground/day09.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day09`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 在 lock_fleet 中调用会话的 ready 方法。 | 两种模式都可以提交舰队。 |
| B | 在 fire 中调用会话的 attack 方法。 | 两种模式都能得到同一目标的射击结果。 |

## 双人实验

先在独立终端运行 `python -m teaching.server`，两位玩家使用不同的名字加入。然后逐个运行以下命令。

```bash
python -m teaching.playground.day09 --connect 127.0.0.1 --name Alice
python -m teaching.playground.day09 --connect 127.0.0.1 --name Bob
```

## 课堂讨论

单人游戏和联机游戏分别在哪里执行规则？

## 分步演示

- [用会话接口指挥本地游戏](increments/01_try_local_commands.py)
- [用相同的操作指挥远程游戏](increments/02_try_remote_commands.py)
