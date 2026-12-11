# gini

Gini impurity of a list of class counts. `1 - sum((count / total)^2)`.

```python
import gini

gini.gini([1, 1])  # 0.5
gini.gini([5, 0])  # 0.0
```

`python gini.py` prints:

```
0.5
0.0
```

## What it does

A pure node is `0`. A two-class split with equal counts is `0.5`. The counts are raw tallies, not probabilities, so `[2, 2]` and `[1, 1]` give the same impurity.

A non-positive total or a negative count raises `ValueError`. `[0, 0]` is rejected.

## Run the tests

```
python -m unittest test_gini.py
```

## Limits

Impurity of one node. No information gain against a parent, and no entropy variant beside it. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
## Arguments

```
python gini.py 1 1
```

```
0.5
```

No arguments still prints both examples above.

`info_gain(parent, children)` is the parent impurity minus the weighted child impurities. A pure split of `[2, 2]` into `[2, 0]` and `[0, 2]` gains `0.5`.
