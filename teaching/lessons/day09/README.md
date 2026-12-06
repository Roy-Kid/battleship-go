# 第 9 课 · 接口

为舰长提供本地或远程会话。Captain 持有会话。deploy_and_fire 通过同一接口完成部署、等待回合、射击并获取结果。

打开 [day09.py](../../playground/day09.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day09`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 通过 self.session 提交舰队，等待己方回合。 | 两种模式都可以提交舰队。 |
| B | 射击并等待报告，返回本次射击结果。 | 两种模式都能得到同一目标的射击结果。 |

## 双人实验

先在独立终端运行 `python -m teaching.server`，两位玩家使用不同的名字加入。然后逐个运行以下命令。

```bash
python -m teaching.playground.day09 --connect 127.0.0.1 --name Alice
python -m teaching.playground.day09 --connect 127.0.0.1 --name Bob
```

## 课堂讨论

更换会话对象后，游戏规则在哪里执行？

## 分步演示

- [用会话接口指挥本地游戏](increments/01_try_local_commands.py)
- [用相同的操作指挥远程游戏](increments/02_try_remote_commands.py)
