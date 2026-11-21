# Day 7 teacher guide · Algorithms

**Classroom question.** The computer has a hundred cells to choose from. Which ones should it skip?

Have four paper cards for the warm-up. The first two tasks use a fixed random seed so the classroom examples can be replayed. Allow a full solo round after task C.

Open the complete checkpoint file with the class. Its game definitions are included above the experiment. Point to the relevant definition, follow the object being created and then run the marked edit. The shared window and rendering support the experiment.

## Two-hour plan

| Minutes | Pages | Activity |
|---|---:|---|
| 0–10 | 1 | Play the reference result and predict one action. |
| 10–25 | 2–4 | Warm-up, worked example and mission map. |
| 25–45 | 5 | Task A. Predict, edit, run and compare. |
| 45–70 | 6–7 | Task B. Predict, edit, run and trace the reason. |
| 70–80 | 8 | Ten-minute break. |
| 80–100 | 9 | Task C. Apply the idea to the bigger result. |
| 100–110 | 10–11 | Partner challenge and debugging. |
| 110–120 | 12 | Individual show-and-tell. |

## What to listen for

- **Task A.** The candidate outlines are (0, 0), (2, 3) and (8, 2). The marker never lands at (4, 4).
- **Task B.** The original water marker is now at (9, 9). Three new picks leave 96 candidates.
- **Task C.** Enemy turn stays visible until the response. The next incoming marker is at a new cell. Then your turn resumes.
- **Partner challenge.** The three incoming cells are distinct. LocalSession gives ComputerOpponent the set of previous targets before each choice.
- **Individual check.** Say the two steps of the targeting algorithm. Explain what information LocalSession gives the opponent.

Collect two predictions before opening the answer on each slide.
Ask students to show the changed line and the effect before moving on.

[Open the deck](day07.html) · [Files and exact edits](../days/day07/increments/README.md)
