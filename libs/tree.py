import matplotlib.pyplot as plt


def tree_diagram(S, sep="", titles=None):
    """Draw a tree diagram for sample space S, a list of sample points like "3HT" or ("Red", "2")."""
    S = [tuple(s) for s in S]
    depth = max(map(len, S))

    def y(node):  # average row of the sample points under this node
        rows = [-i for i, s in enumerate(S) if s[: len(node)] == node]
        return sum(rows) / len(rows)

    plt.figure(figsize=(1.5 * depth + 2, 0.35 * len(S) + 1))
    for s in S:
        for k in range(1, len(s) + 1):
            plt.plot([k - 1, k], [y(s[: k - 1]), y(s[:k])], color="tab:blue")
            plt.text(
                k, y(s[:k]), s[k - 1], ha="center", va="center", backgroundcolor="white"
            )
        plt.text(depth + 0.8, y(s), sep.join(s), ha="center", va="center")
    for x, title in zip([*range(1, depth + 1), depth + 0.8], titles or []):
        plt.text(x, 0.9, title, ha="center", va="bottom", fontweight="bold")
    plt.xlim(-0.2, depth + 1.6)
    plt.ylim(-len(S) + 0.5, 1.5)
    plt.axis("off")
    plt.show()
