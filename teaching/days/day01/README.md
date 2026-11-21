# Day 1: Data and operations

Two hours. Core programming concept: **data and operations**. Other syntax is review or teacher-supplied support.

## Core concept: data and operations

**Definition:** Data are values a program stores and uses. An operation reads, combines or changes values to produce a result.

**Example:**

```python
x = 200             # Data: an integer stored with a name
x = x + 40          # Operation: addition, then assignment
print(x)            # Operation: display the result, 240
```

**Explain it:** Identify the data, operation and result in x = x + 40. Predict before running.

The game feature is an application of this concept. Assess whether you can explain and use the concept, as well as run the game.

## Run

Enter this directory in an active Python 3.13 environment:

```bash
python main.py
```

Follow the recommended [incremental route](increments/README.md): a complete scene, image transforms, then combined keyboard controls. Play `main.py` for five minutes first: arrows move, R rotates, +/- scales and Space resets. The equals key also enlarges the ship.

`starter.py` retains the original task of adding a ship to a sea-only window. `python_basics.py` is a syntax reference.

## Student tasks

Run each experiment, change its angle, dimensions and coordinates, and observe the effect. Then follow Combine A–E in `03_combined.py` to put state, key handling and drawing into one program.

## Teacher supplied

All experiments use the shared [window](../../window.py). Focus on the marked sections. `main.py` and `03_combined.py` are combined reference solutions.

## Challenge and checks

Change the title, draw another ship at a different location, or comment out the sea drawing before changing the background color. Predict, run, explain, and save a working version after each step.

Keep this lesson inside the full teaching folder to use the shared assets. Sea: Water+ / ninjikin. Ships: Sea Warfare set. See [course credits](../../README.md#assets).
