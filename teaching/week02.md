# Days 6–10 · From a practice round to a tested game

Learners arrive with ships, placement checks and shot results. Keep the same rhythm each day. Play the expected result, collect predictions, let students make the edits, then have them explain what happened.

| Day | Main idea | Students do | Evidence |
|---|---|---|---|
| [6](days/day06/increments/README.md) | State machines | Lock fleets, pass the turn and finish a scripted practice match | A student explains what permits a shot and why a click after victory changes no score. |
| [7](days/day07/increments/README.md) | Algorithms | Filter targets and plug a computer player into local play | Three observed computer targets are distinct. |
| [8](days/day08/increments/README.md) | Serialization | Encode, decode and exchange a shot command | Sender and receiver report the same name and coordinates. |
| [9](days/day09/increments/README.md) | Interfaces | Send the same kind of request to solo and remote sessions | The target marker in one window matches the incoming marker in the other. |
| [10](days/day10/increments/README.md) | Testing | Reproduce a duplicated counter update, fix it and verify with a partner | A before-and-after assertion and a short playable demo. |

## Prepare

Set up Python 3.13 and Pygame 2.6.1. Give each learner a working copy of the full teaching folder, with the shared assets and slides. See the [course index](README.md#course-materials) for each deck and teacher guide. Run the repository checks and the Day 10 checks in the [setup guide](README.md#prepare-before-class).

For Day 8, prepare a radio server and two terminals on port 65433. For Days 9–10, prepare the game server and two distinctly named clients on port 65432. A local server and two clients on one machine is a fallback for an unavailable classroom LAN. Day 8 can also use paper JSON messages. For Days 9–10, pairs can run the solo game and trace a local session call.

## Partner work

In each pair, the person at the keyboard explains a prediction before running. The other person records the observation and then takes a turn at the keyboard. Keep a short record for the final exercise.

| Action | Expected | Observed | What to investigate |
|---|---|---|---|
| Fire twice at one cell on separate turns | The repeat leaves the shot count and turn as they were. | Record what you see. | Read the membership check in Board.receive_shot(). |
| Both players choose to rematch | The second vote returns the game to placement with clear shot records. | Record what you see. | Read the rematch vote and round number. |

For the last ten minutes, give each learner a short demonstration. Ask them to show one source edit, play the resulting action and explain one check supporting the result.
