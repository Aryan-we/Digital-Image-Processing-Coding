import cv2
import numpy as np

# Read image
img = cv2.imread("pic3.jpg")

# Laplacian kernel
kernel = np.array([
    [0, -1, 0],
    [-1, 4, -1],
    [0, -1, 0]
])

# Apply Laplacian filter
lap = cv2.filter2D(img, cv2.CV_64F, kernel)

# Sharpen image
sharp = img.astype(np.float64) + lap

sharp = np.clip(sharp, 0, 255).astype(np.uint8)

# Display
cv2.imshow("Original Image", img)
cv2.imshow("Laplacian Image", cv2.convertScaleAbs(lap))
cv2.imshow("Sharpened Image", sharp)

cv2.waitKey(0)
cv2.destroyAllWindows()