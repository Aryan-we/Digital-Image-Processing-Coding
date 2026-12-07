from collections import deque
import cv2
import matplotlib.pyplot as plt
import numpy as np


def n4(r, c, shape):
    rows, cols = shape
    pts = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
    return [(nr, nc) for nr, nc in pts if 0 <= nr < rows and 0 <= nc < cols]


def nd(r, c, shape):
    rows, cols = shape
    pts = [(r - 1, c - 1), (r - 1, c + 1), (r + 1, c - 1), (r + 1, c + 1)]
    return [(nr, nc) for nr, nc in pts if 0 <= nr < rows and 0 <= nc < cols]


def is_m_adjacent(img, p, q, v_set):
    if int(img[p]) not in v_set or int(img[q]) not in v_set:
        return False
    if q in n4(p[0], p[1], img.shape):
        return True
    if q in nd(p[0], p[1], img.shape):
        shared = set(n4(p[0], p[1], img.shape)) & set(n4(q[0], q[1], img.shape))
        return not any(int(img[r, c]) in v_set for r, c in shared)
    return False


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

        candidates = (
            n4(*curr, img.shape)
            if mode == "4"
            else n4(*curr, img.shape) + nd(*curr, img.shape)
        )
        for nxt in candidates:
            if nxt in visited or int(img[nxt]) not in v_set:
                continue
            if mode == "m" and not is_m_adjacent(img, curr, nxt, v_set):
                continue
            if nxt == q:
                return path + [nxt]
            visited.add(nxt)
            queue.append(path + [nxt])

    return None


def run_demo():
    # Create a sample intensity matrix using NumPy (and convert via cv2 for consistency)
    raw = np.array(
        [
            [0, 1, 1, 0],
            [0, 2, 0, 1],
            [0, 0, 1, 1],
            [2, 0, 0, 1],
        ],
        dtype=np.uint8,
    )
    # Round-trip through OpenCV grayscale buffer to demonstrate cv2 usage
    _, encoded = cv2.imencode(".png", raw)
    img = cv2.imdecode(encoded, cv2.IMREAD_GRAYSCALE)

    V = {0,1, 2}
    p = (1, 1)
    q = (2, 3)

    modes = ["4", "8", "m"]
    fig, axes = plt.subplots(1, 3, figsize=(13, 4))

    for ax, mode in zip(axes, modes):
        path = find_path(img, p, q, V, mode=mode)
        print(f"Mode '{mode}' path from {p} to {q} (V={V}): {path}")

        ax.imshow(img, cmap="gray", vmin=0, vmax=max(2, int(img.max())))
        for r in range(img.shape[0]):
            for c in range(img.shape[1]):
                val = int(img[r, c])
                ax.text(c, r, str(val), ha="center", va="center", color="yellow", fontsize=11)

        if path:
            ys, xs = zip(*path)
            ax.plot(xs, ys, "-o", color="cyan", linewidth=2, markersize=6, label="Path")

        ax.scatter([p[1]], [p[0]], color="lime", s=110, edgecolors="black", zorder=5, label="p")
        ax.scatter([q[1]], [q[0]], color="red", s=110, edgecolors="black", zorder=5, label="q")
        ax.set_xticks(range(img.shape[1]))
        ax.set_yticks(range(img.shape[0]))
        ax.set_title(f"{mode}-Adjacency")
        ax.legend(loc="upper right", fontsize=8)

    plt.suptitle(f"Moving from p={p} to q={q} with V={sorted(V)}")
    plt.tight_layout()
    plt.savefig("demo_paths.png", dpi=150)
    print("Saved visualization to demo_paths.png")
    plt.show()


if __name__ == "__main__":
    run_demo()

