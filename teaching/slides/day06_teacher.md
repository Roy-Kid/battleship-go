# Day 6 teacher guide · State machines

**Classroom question.** The same click can be allowed or blocked. What changed?

Use coins or cards for the hands-on turn trace. Practice with the visible three-ship training fleet. Give students time to play a perfect and a one-miss round.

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

- **Task A.** The original opens in placement with no turn. The edited version opens in battle with Gold's turn. Pressing Space in the original has the same runtime effect.
- **Task B.** Gold hits and the turn passes to Blue. The second Gold click is blocked. Space gives Blue a hit at (0, 0), then the turn returns to Gold.
- **Task C.** Gold wins at 340 points. Further clicks cannot change the score. With blue_row = 0, Blue opens at (0, 0) and hits.
- **Partner challenge.** Gold still scores 340. The one-miss run records 10 shots. That water shot earns zero points and gives Blue a turn.
- **Individual check.** Name the event that starts battle, the event that ends it and one action that is disallowed in each phase.

Collect two predictions before opening the answer on each slide.
Ask students to show the changed line and the effect before moving on.

[Open the deck](day06.html) · [Files and exact edits](../days/day06/increments/README.md)
