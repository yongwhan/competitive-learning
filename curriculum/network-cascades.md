# When does influence reach the whole graph?

Start with one active vertex. In each round, a vertex becomes active once enough of its neighbors are active. It stays active once it switches. Unlike an ordinary reachability search, one active neighbor might be insufficient.

These exercises use a path and a star on four vertices. For a vertex of degree d, draw its required number of active neighbors uniformly from 1 through d. Draw once at the start, independently for each nonseed vertex. Equivalently, draw a uniform threshold on [0, 1] and switch when the active fraction reaches it. The integer form lets us enumerate both examples exactly.

## Predict, then run

1. On the path `0–1–2–3`, seed vertex 0. If vertex 1 needs two active neighbors, where does the process stop? List the possible final sizes and their probabilities.
2. On the star with center 0 and leaves 1, 2, and 3, seed leaf 1. What must the center draw for the entire star to switch?
3. Compare the expected final size and the probability that all four vertices switch. Do the two measures give the same comparison?

From the repository root, run the [enumerator](network_cascades.py) with Python 3. It needs no packages or network access.

```sh
python3 curriculum/network_cascades.py
```

| Seed | Expected final size | Probability all four switch |
| --- | ---: | ---: |
| Path end | 2 | 1/4 |
| Path interior | 3 | 1/2 |
| Star leaf | 2 | 1/3 |
| Star center | 4 | 1 |

For the path end, the cascade stops at size 1 half the time. It stops at size 2 when vertex 1 requires one neighbor and vertex 2 requires two. That happens one quarter of the time, leaving the remaining quarter for size 4. For the star leaf, the center needs one neighbor in one of its three possible draws. When it activates, both other leaves follow. The two seeds have the same expected size and different probabilities of reaching everyone.

To check your understanding, explain why neither run can stop at size 3, and why drawing a new threshold every round would change the experiment. The enumerator is for tiny, connected graphs. The number of possible assignments is the product of the degrees of the nonseed vertices.

The distinction between expected spread and the probability of a complete cascade comes from [A Simple Model of Cascades in Networks](https://www.inet.ox.ac.uk/publications/a-simple-model-of-cascades-in-networks), by Yongwhan Lim, Asuman Ozdaglar, and Alexander Teytelboym (2016). This teaching lab uses original examples.
