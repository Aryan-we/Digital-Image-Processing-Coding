#1. Euclidean Distance
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = np.zeros((300, 300), dtype=np.uint8)

p1 = (50, 50)
p2 = (200, 200)

distance = np.sqrt((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2)

cv2.line(img, p1, p2, 255, 2)
cv2.circle(img, p1, 5, 255, -1)
cv2.circle(img, p2, 5, 255, -1)

print("Euclidean Distance:", distance)

plt.imshow(img, cmap='gray')
plt.title("Euclidean Distance")
plt.show()
#2.Chessbox Distance
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = np.zeros((300, 300), dtype=np.uint8)

p1 = (50, 50)
p2 = (200, 200)

distance = max(abs(p2[0]-p1[0]), abs(p2[1]-p1[1]))

cv2.line(img, p1, p2, 255, 2)
cv2.circle(img, p1, 5, 255, -1)
cv2.circle(img, p2, 5, 255, -1)

print("Chessboard Distance:", distance)

plt.imshow(img, cmap='gray')
plt.title("Chessboard Distance")
plt.show()

#3.City Box Distance

import cv2
import numpy as np
import matplotlib.pyplot as plt

img = np.zeros((300, 300), dtype=np.uint8)

p1 = (50, 50)
p2 = (200, 200)

distance = abs(p2[0]-p1[0]) + abs(p2[1]-p1[1])

cv2.line(img, p1, (200, 50), 255, 2)
cv2.line(img, (200, 50), p2, 255, 2)

cv2.circle(img, p1, 5, 255, -1)
cv2.circle(img, p2, 5, 255, -1)

print("City Block Distance:", distance)

plt.imshow(img, cmap='gray')
plt.title("City Block Distance")
plt.show()
