import cv2
import numpy as np

import cv2
import numpy as np

img = cv2.imread("pic2.jpg", 0)

if img is None:
    print("Image not found!")
    exit()

rows, cols = img.shape

# Mean Filter
kernel = np.ones((3, 3), np.float32) / 9
mean = cv2.filter2D(img, -1, kernel)

# Median Filter
median = cv2.medianBlur(img, 3)

# Create resizable windows
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Mean Filter", cv2.WINDOW_NORMAL)
cv2.namedWindow("Median Filter", cv2.WINDOW_NORMAL)

# Resize display windows
cv2.resizeWindow("Original Image", 600, 500)
cv2.resizeWindow("Mean Filter", 600, 500)
cv2.resizeWindow("Median Filter", 600, 500)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Mean Filter", mean)
cv2.imshow("Median Filter", median)

cv2.waitKey(0)
cv2.destroyAllWindows()

#gaussian filter 
img=cv2.imread("pic3.jpg",0)

gaussian=cv2.GaussianBlur(img,(3,3),0)
cv2.imshow("Gaussian Filter Image",gaussian)
cv2.waitKey(0)
#weighted average filter
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read image
img = cv2.imread('pic2.jpg', 0)

if img is None:
    print("Image not found!")
    exit()

# Weighted Average Kernel
kernel = np.array([
    [1, 2, 1],
    [2, 4, 2],
    [1, 2, 1]
], dtype=np.float32) / 16

# Apply Weighted Average Filter
result = cv2.filter2D(img, -1, kernel)

# Display images
plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title("Original Image")
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(result, cmap='gray')
plt.title("Weighted Average Filter")
plt.axis('off')

plt.tight_layout()
plt.show()

#adaptive filter


import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('pic2.jpg', 0)

if img is None:
    print("Image not found!")
    exit()

img = img.astype(np.float32)

# Local mean
mean = cv2.blur(img, (3, 3))

# Local mean of squares
mean_sq = cv2.blur(img ** 2, (3, 3))

# Local variance
variance = mean_sq - mean ** 2

# Noise variance
noise_var = np.mean(variance)

# Adaptive filter
result = img - (noise_var / (variance + 1e-8)) * (img - mean)

result = np.clip(result, 0, 255).astype(np.uint8)

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title('Original Image')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(result, cmap='gray')
plt.title('Adaptive Filter')
plt.axis('off')

plt.show()


# Min-max filter
min_filter = cv2.erode(img, np.ones((3, 3), np.uint8))

# Max Filter
max_filter = cv2.dilate(img, np.ones((3, 3), np.uint8))

plt.figure(figsize=(10, 5))

plt.subplot(1, 3, 1)
plt.imshow(img, cmap='gray')
plt.title('Original Image')
plt.axis('off')

plt.subplot(1, 3, 2)
plt.imshow(min_filter, cmap='gray')
plt.title('Min Filter')
plt.axis('off')

plt.subplot(1, 3, 3)
plt.imshow(max_filter, cmap='gray')
plt.title('Max Filter')
plt.axis('off')

plt.show()
