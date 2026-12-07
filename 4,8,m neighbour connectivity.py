
from collections import deque
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 4 direct neighbours
def n4(r, c, shape):
    rows, cols = shape
    pts = [
        (r - 1, c), (r + 1, c),
        (r, c - 1), (r, c + 1)
    ]
    return [(nr, nc) for nr, nc in pts
            if 0 <= nr < rows and 0 <= nc < cols]


# 4 diagonal neighbours
def nd(r, c, shape):
    rows, cols = shape
    pts = [
        (r - 1, c - 1), (r - 1, c + 1),
        (r + 1, c - 1), (r + 1, c + 1)
    ]
    return [(nr, nc) for nr, nc in pts
            if 0 <= nr < rows and 0 <= nc < cols]


# 8 neighbours
def n8(r, c, shape):
    return n4(r, c, shape) + nd(r, c, shape)


# M-adjacency
def is_m_adjacent(img, p, q, v_set):
    if int(img[p]) not in v_set or int(img[q]) not in v_set:
        return False

    if q in n4(p[0], p[1], img.shape):
        return True

    if q in nd(p[0], p[1], img.shape):
        shared = set(n4(p[0], p[1], img.shape)) & set(
            n4(q[0], q[1], img.shape)
        )
        return not any(int(img[r, c]) in v_set for r, c in shared)

    return False


# BFS path finding
def find_path(img, p, q, V, mode="m"):
    v_set = set(V)

    if int(img[p]) not in v_set or int(img[q]) not in v_set:
        return None

    if p == q:
        return [p]

    queue = deque([[p]])
    visited = {p}

    while queue:
        path = queue.popleft()
        curr = path[-1]

        if mode == "4":
            candidates = n4(*curr, img.shape)
        elif mode == "d":
            candidates = nd(*curr, img.shape)
        else:
            candidates = n8(*curr, img.shape)

        for nxt in candidates:
            if nxt in visited or int(img[nxt]) not in v_set:
                continue

            if mode == "m" and not is_m_adjacent(
                img, curr, nxt, v_set
            ):
                continue

            if nxt == q:
                return path + [nxt]

            visited.add(nxt)
            queue.append(path + [nxt])

    return None


# Main program
def run_demo():

    raw = np.array(
        [
            [0, 1, 1, 0],
            [0, 2, 0, 1],
            [0, 0, 1, 1],
            [2, 0, 0, 1]
        ],
        dtype=np.uint8
    )

    _, encoded = cv2.imencode(".png", raw)
    img = cv2.imdecode(encoded, cv2.IMREAD_GRAYSCALE)

    V = {1, 2}
    p = (1, 1)
    q = (2, 3)

    modes = ["4", "d", "8", "m"]

    fig, axes = plt.subplots(1, 4, figsize=(18, 5))

    for ax, mode in zip(axes, modes):

        path = find_path(img, p, q, V, mode)

        print(f"\n{mode}-Adjacency")
        print("Path from P to Q:", path)

        ax.imshow(img, cmap="gray", vmin=0, vmax=2)

        # Display pixel values
        for r in range(img.shape[0]):
            for c in range(img.shape[1]):
                ax.text(
                    c, r, str(int(img[r, c])),
                    ha="center", va="center",
                    color="yellow", fontsize=12
                )

        # Highlight 4 diagonal neighbours of P
        diagonal = nd(p[0], p[1], img.shape)

        for i, (r, c) in enumerate(diagonal):
            ax.scatter(
                c, r,
                color="orange",
                s=130,
                marker="s",
                edgecolors="black",
                label="Diagonal Neighbours" if i == 0 else None,
                zorder=4
            )

        # Draw path from P to Q
        if path:
            ys, xs = zip(*path)
            ax.plot(
                xs, ys, "-o",
                color="cyan",
                linewidth=2,
                markersize=7,
                label="Path",
                zorder=3
            )

        # Starting pixel P
        ax.scatter(
            [p[1]], [p[0]],
            color="lime", s=120,
            edgecolors="black",
            label="P", zorder=5
        )

        # Destination pixel Q
        ax.scatter(
            [q[1]], [q[0]],
            color="red", s=120,
            edgecolors="black",
            label="Q", zorder=5
        )

        ax.set_xticks(range(img.shape[1]))
        ax.set_yticks(range(img.shape[0]))

        titles = {
            "4": "4-Adjacency",
            "d": "Diagonal Adjacency",
            "8": "8-Adjacency",
            "m": "M-Adjacency"
        }

        ax.set_title(titles[mode])
        ax.legend(loc="upper right", fontsize=7)

    plt.suptitle(
        f"Pixel Connectivity: P={p}, Q={q}, V={sorted(V)}",
        fontsize=14
    )

    plt.tight_layout()
    plt.savefig("demo_paths.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    run_demo()
