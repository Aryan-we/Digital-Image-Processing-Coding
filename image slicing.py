import cv2
import matplotlib.pyplot as plt

img = cv2.imread("pic2.jpg", 0)

if img is None:
    print("Image not found")
    exit()

# Get image dimensions
h, w = img.shape

# Divide image into four parts
top_left = img[:h//2, :w//2]
top_right = img[:h//2, w//2:]
bottom_left = img[h//2:, :w//2]
bottom_right = img[h//2:, w//2:]

# Display all slices
plt.figure(figsize=(8, 6))

plt.subplot(2, 2, 1)
plt.title("Top Left")
plt.imshow(top_left, cmap='gray')

plt.subplot(2, 2, 2)
plt.title("Top Right")
plt.imshow(top_right, cmap='gray')

plt.subplot(2, 2, 3)
plt.title("Bottom Left")
plt.imshow(bottom_left, cmap='gray')

plt.subplot(2, 2, 4)
plt.title("Bottom Right")
plt.imshow(bottom_right, cmap='gray')

plt.tight_layout()
plt.show()  