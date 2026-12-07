#1.rotation and flipping
import cv2
import numpy as np
img = cv2.imread("pic3.jpg",0)

if img is None:
    print("Image not found! Check image path.")
    exit()

height, width = img.shape[:2]
print("Height:", height)
print("Width:", width)

matrix = cv2.getRotationMatrix2D(
    (width//2, height//2), 90, 1
)
rotate = cv2.warpAffine(img, matrix, (width, height))
flip = cv2.flip(img, 0)

cv2.imshow("Original Image", img)
cv2.imshow("Rotate Image", rotate)
cv2.imshow("Flipping Image", flip)

cv2.waitKey(0)


#2. Translation

import cv2
import numpy as np

img = cv2.imread("pic2.jpg")

if img is None:
    print("Image not found!")
    exit()

rows, cols = img.shape[:2]

# Translation matrix
M = np.float32([
    [1, 0, 100],
    [0, 1, 50]
])


result = cv2.warpAffine(img, M, (cols + 100, rows + 50))
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Translated Image", cv2.WINDOW_NORMAL)

# Set window dimensions
cv2.resizeWindow("Original Image", 800, 600)
cv2.resizeWindow("Translated Image", 800, 600)

cv2.imshow("Original Image", img)
cv2.imshow("Translated Image", result)

cv2.waitKey(0)
cv2.destroyAllWindows()

#3.Resizing
import cv2
img=cv2.imread("photo.jpeg")
resize=cv2.resize(img,(400,400))
cv2.imshow("Resize Image",resize)
cv2.waitKey(0)
cv2.destroyAllWindows()