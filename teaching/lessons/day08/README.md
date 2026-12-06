# 第 8 课 · 序列化

把目标坐标编码成 JSON 消息。json.dumps 把 Python 数据编码成文本，json.loads 将文本还原成数据。

打开 [day08.py](../../playground/day08.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day08`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 在 pack_shot 中编码射击字典，action 取 attack。 | 终端显示一条 JSON 消息。 |
| B | 在 read_shot 中解码并返回 x 和 y。 | 终端打印 (3, 4)，收发双方看到同一坐标。 |

## 双人实验

先在独立终端运行 `python -m teaching.lessons.day08.radio`，先启动接收端，再启动发送端。然后逐个运行以下命令。

```bash
python -m teaching.playground.day08 --connect 127.0.0.1 --name Bob --listen
python -m teaching.playground.day08 --connect 127.0.0.1 --name Alice
```

## 课堂讨论

接收方需要哪些字段才能知道射击的位置？

## 分步演示

- [把射击命令编码成 JSON](increments/01_pack_a_shot.py)
- [解码收到的目标坐标](increments/02_read_the_signal.py)
- [和同学交换 JSON 射击消息](increments/03_radio_a_partner.py)
