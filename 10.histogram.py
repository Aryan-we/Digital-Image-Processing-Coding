import cv2
import matplotlib.pyplot as plt

img = cv2.imread("photo.jpeg", 0)

hist = cv2.calcHist([img], [0], None, [256], [0, 256])

plt.plot(hist)
plt.title("Image Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

plt.show()