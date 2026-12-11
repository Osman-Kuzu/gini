"""gini

A split in a tree is useful only if the classes separate. gini is Gini impurity of class counts.

Standard library only. No network calls.
"""
import sys

def gini(counts):
    total = sum(counts)
    if total <= 0 or any(c < 0 for c in counts):
        raise ValueError("counts")
    return 1 - sum((c / total) ** 2 for c in counts)


def info_gain(parent, children):
    total = sum(parent)
    if not children or sum(sum(c) for c in children) != total:
        raise ValueError("counts")
    gain = gini(parent)
    for child in children:
        gain -= (sum(child) / total) * gini(child)
    return gain


def main():
    if len(sys.argv) > 1:
        try:
            counts = [int(a) for a in sys.argv[1:]]
            print(gini(counts))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python gini.py COUNT ...\n")
            raise SystemExit(2)
        return

    print(gini([1, 1]))
    print(gini([5, 0]))



if __name__ == "__main__":
    main()
