# Day 8 · Serialization

Send coordinates as a JSON message. json.dumps turns Python data into text. json.loads turns that text back into Python data.

## Edit and run

Open [day08.py](../../playground/day08.py). This is the file you edit today.

```bash
python -m teaching.playground.day08
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Encode the shot dictionary in pack_shot. | The terminal prints a JSON object. |
| B | Decode JSON in read_shot and return x and y. | The terminal prints (3, 4). Two radio participants see the same coordinates. |

### Partner radio

Start `python -m teaching.lessons.day08.radio` in a separate terminal. Start the listener first.

```bash
python -m teaching.playground.day08 --connect 127.0.0.1 --name Bob --listen
python -m teaching.playground.day08 --connect 127.0.0.1 --name Alice
```

The listener waits for one shot. Both students should see coordinates `(3, 4)`.

## Explain what happened

Which fields will the receiver need to show the same target?

## Teacher demonstrations

- [01_pack_a_shot](increments/01_pack_a_shot.py)
- [02_read_the_signal](increments/02_read_the_signal.py)
- [03_radio_a_partner](increments/03_radio_a_partner.py)
