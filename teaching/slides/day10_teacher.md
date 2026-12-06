# Day 10 · Testing · Teacher guide

Test the behavior of a shot counter. A RepeatShotTest creates a fresh counter for each test. It fires at the same cell twice and checks the accepted shot count.

Before class, run `python -m teaching.playground.day10 --answer`. Open [the playground](../playground/day10.py), [the task map](../lessons/day10/README.md) and [the slides](day10.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below with the class. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
class RepeatShotTest(TestCase):
    # setUp fires twice at the same cell.
    def test_count(self):
        self.assertEqual(self.counter.count, 1)
```

## Expected observations

- **A** The board rejects the repeat, but the assertion sees a count of two.
- **B** The count is one and the program prints PASS.

Ask the class. Which object rejects the repeated shot? Which object checks the count?

### Final demo

After the assertion passes, run `python -m teaching.game` and demonstrate the related rule in a match.
