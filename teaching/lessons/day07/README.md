# Day 7 · Algorithms

Pick an untried target for the computer. Start with all cells. Discard cells in the set of previous targets. Choose from the candidates that remain.

## Edit and run

Open [day07.py](../../playground/day07.py). This is the file you edit today.

```bash
python -m teaching.playground.day07
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Loop over the grid and collect only fresh targets. | Previously tried cells are absent from the list. |
| B | Use self.rng.choice to select a candidate. | Three different targets print, and the game opens with this opponent. |


## Explain what happened

What happens if you choose before filtering?

## Teacher demonstrations

- [01_pick_a_cell](increments/01_pick_a_cell.py)
- [02_rule_out_repeats](increments/02_rule_out_repeats.py)
- [03_play_the_computer](increments/03_play_the_computer.py)
