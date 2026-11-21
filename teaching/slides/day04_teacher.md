# Day 4 teacher guide · Object composition

**Classroom question.** Can these ships share one board without colliding?

Draw a small paper grid and use two strips as ships. Review tuple coordinates. If a student asks, show how place() writes to the collection only after validation.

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

- **Task A.** One board holds two ships. The panel lists Scout and Cruiser.
- **Task B.** The new Scout covers (8, 1) and (9, 1). A start at (9, 1) would need column 10.
- **Task C.** The first overlaps Cruiser at (6, 2). The second succeeds, giving Scout (4, 5) and (5, 5).
- **Partner challenge.** Row 7 works and uses rows 7, 8 and 9. Row 8 needs row 10, so the board rejects it.
- **Individual check.** Explain what the Ship can calculate by itself and what the Board checks before accepting a placement.

Collect two predictions before opening the answer on each slide.
Ask students to show the changed line and the effect before moving on.

[Open the deck](day04.html) · [Files and exact edits](../days/day04/increments/README.md)
