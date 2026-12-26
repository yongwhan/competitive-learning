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
