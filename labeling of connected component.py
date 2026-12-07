# 4 neighbour labeling
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Binary image
img = np.array([
    [1, 1, 0, 0, 1],
    [1, 1, 0, 0, 1],
    [0, 0, 1, 1, 0],
    [0, 0, 1, 1, 0]
], dtype=np.uint8)


num, labels = cv2.connectedComponents(
    img, connectivity=4
)

print("Total components:", num - 1)
print("Labelled Image:\n", labels)

# Display images
plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title("Binary Image")
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(labels, cmap='jet')
plt.title("4-Connected Labels")
plt.axis('off')

plt.show()

#8-neighbour connectivity
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = np.array([
    [1, 1, 0, 0, 1],
    [1, 1, 0, 0, 1],
    [0, 0, 1, 1, 0],
    [0, 0, 1, 1, 0]
], dtype=np.uint8)

num, labels = cv2.connectedComponents(
    img, connectivity=8
)

print("Total components:", num - 1)
print("Labelled Image:\n", labels)

plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title("Binary Image")
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(labels, cmap='jet')
plt.title("8-Connected Labels")
plt.axis('off')

plt.show()

#m-neighbour Connected Component Labelling
import numpy as np
import matplotlib.pyplot as plt
from collections import deque

img = np.array([
    [1, 1, 0, 0, 1],
    [1, 1, 0, 0, 1],
    [0, 0, 1, 1, 0],
    [0, 0, 1, 1, 0]
], dtype=np.uint8)

rows, cols = img.shape
labels = np.zeros((rows, cols), dtype=int)

N4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
ND = [(-1, -1), (-1, 1), (1, -1), (1, 1)]

def bfs(sr, sc, label):
    q = deque([(sr, sc)])
    labels[sr, sc] = label

    while q:
        r, c = q.popleft()

        # 4-neighbours
        for dr, dc in N4:
            nr, nc = r + dr, c + dc

            if (0 <= nr < rows and 0 <= nc < cols
                and img[nr, nc] == 1
                and labels[nr, nc] == 0):

                labels[nr, nc] = label
                q.append((nr, nc))

        # Diagonal neighbours
        for dr, dc in ND:
            nr, nc = r + dr, c + dc

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            if img[nr, nc] != 1 or labels[nr, nc] != 0:
                continue

            common = [(r, nc), (nr, c)]

            if all(img[x, y] == 0 for x, y in common):
                labels[nr, nc] = label
                q.append((nr, nc))


count = 0

for r in range(rows):
    for c in range(cols):
        if img[r, c] == 1 and labels[r, c] == 0:
            count += 1
            bfs(r, c, count)

print("Total components:", count)
print("Labelled Image:\n", labels)

plt.imshow(labels, cmap='jet')
plt.title("m-Connected Labels")
plt.axis('off')
plt.show()