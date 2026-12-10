"""gini

A split in a tree is useful only if the classes separate. gini is Gini impurity of class counts.

Standard library only. No network calls.
"""
def gini(counts):
    total = sum(counts)
    if total <= 0 or any(c < 0 for c in counts):
        raise ValueError("counts")
    return 1 - sum((c / total) ** 2 for c in counts)

def main():
    print(gini([1, 1]))
    print(gini([5, 0]))


if __name__ == "__main__":
    main()
