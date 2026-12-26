# Learner and instructor workflow validation

Use a fresh extraction of the public archive. Install the required tools first, then disconnect from the network. This exercises what learners or instructors can do with only the materials and tools on hand.

## Learner rehearsal

Follow the [first-session walkthrough](courses/science-honors-program/fall-2026/start-here.md) from the extracted folder.

| Check | Pass condition | Rehearsal result |
| --- | --- | --- |
| Acquire the materials | The public ZIP opens without a GitHub session | Anonymous download returned an archive |
| Find and build the example | Build from the extraction root and sort 2, 1, 2 | Printed `1 2 2` |
| Diagnose a wrong answer | Run the checker against an executable with missing output | Exited with failure and printed the first input, expected output, and actual output |
| Check your solution | Rebuild a correct solution and rerun the same command | All four Positive increments fixtures passed |
| Continue offline | Find a workshop task and a Contest 4 exercise with an executable checker | All four Matrix Fibonacci fixtures and all four Pairs on a shelf fixtures passed |

The command rehearsal used GCC and Python 3.12 in a Linux container with networking disabled, with no Git checkout metadata inside the extracted folder. It exercised both POSIX command blocks in the guide. This is a staff-side rehearsal. For a first-time learner pilot, hand the participant only the archive and the start link. Record whether they found the guide, built the example, fixed a failing solution, and chose a next exercise. Note the elapsed time and where they asked for help, without collecting names.

## Instructor rehearsal

Start at the [offline facilitator plan](training-camps/mexico-2026/dynamic-programming/facilitator.md#run-the-workshop-offline). Give the [handout](training-camps/mexico-2026/dynamic-programming/handout.md) to the learner, and keep the answer key for the debrief.

| Check | Pass condition | Rehearsal result |
| --- | --- | --- |
| Prepare the room | Find the handout, answer key, and five page cues in the local 34-slide PDF | Pages 2, 13, 24, 32, and 34 matched the cited block headings |
| Rehearse with a compiler | Build the four references from the archive root and run the preflight | All 15 fixtures passed; the nine handout and boundary inputs matched the answer key |
| Rehearse on paper | Derive the main answers independently without the executables | F(10) = 55, diameter = 4 edges, palindrome count = 9, and minimum cut cost = 19 |
| Grade the exit check | Apply the same four criteria to a full response and a response missing an edge case | The model responses scored 4/4 and 3/4 |

The compiler rehearsal used a fresh extracted tree in network-disabled Linux. The paper branch checked the trace and grading logic, not classroom pacing. For an instructor pilot, have an instructor prepare from the printed plan alone. Record setup time, which schedule blocks they finish, whether the paper route is usable when a compiler is unavailable, and whether the rubric yields consistent marks. Record observations without participant names.
