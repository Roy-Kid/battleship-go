# Day 8 · Serialization

Send a Shot over the radio. A Shot owns its sender and coordinates. to_json produces wire text. The class method from_json constructs a new Shot from that text.

## Edit and run

Open [day08.py](../../playground/day08.py). This is the file you edit today.

```bash
python -m teaching.playground.day08
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Encode the sender, action and target in PracticeShot.to_json. | The terminal prints a JSON object. |
| B | In from_json, parse the message and construct an instance with cls. | The terminal prints (3, 4). Two radio participants see the same coordinates. |

### Partner radio

Start `python -m teaching.lessons.day08.radio` in a separate terminal. Start the listener first.

```bash
python -m teaching.playground.day08 --connect 127.0.0.1 --name Bob --listen
python -m teaching.playground.day08 --connect 127.0.0.1 --name Alice
```

The listener waits for one shot. Both students should see coordinates `(3, 4)`.

## Explain what happened

How can two different Shot instances describe the same target?

## Teacher demonstrations

- [01_pack_a_shot](increments/01_pack_a_shot.py)
- [02_read_the_signal](increments/02_read_the_signal.py)
- [03_radio_a_partner](increments/03_radio_a_partner.py)
