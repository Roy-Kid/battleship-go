# 第 8 课 · 序列化

通过无线电传输 Shot 对象。Shot 保存发送者和目标坐标。to_json 将它编码为文本，类方法 from_json 从文本创建一个新的 Shot。

打开 [day08.py](../../playground/day08.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day08`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 在 PracticeShot.to_json 中编码玩家、动作和坐标。 | 终端显示一条 JSON 消息。 |
| B | 在 from_json 中解析消息并用 cls 构造实例。 | 终端打印 (3, 4)，收发双方看到同一坐标。 |

## 双人实验

先在独立终端运行 `python -m teaching.lessons.day08.radio`，先启动接收端，再启动发送端。然后逐个运行以下命令。

```bash
python -m teaching.playground.day08 --connect 127.0.0.1 --name Bob --listen
python -m teaching.playground.day08 --connect 127.0.0.1 --name Alice
```

## 课堂讨论

两个不同的 Shot 对象怎样表示同一个目标？

## 分步演示

- [把射击命令编码成 JSON](increments/01_pack_a_shot.py)
- [解码收到的目标坐标](increments/02_read_the_signal.py)
- [和同学交换 JSON 射击消息](increments/03_radio_a_partner.py)
