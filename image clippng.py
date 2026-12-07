import cv2
import matplotlib.pyplot as plt

img = cv2.imread("photo.jpeg")

if img is None:
    print("Image not found")
    exit()

# Image clipping
clip = img[50:250, 100:300]
 
plt.subplot(1, 2, 1)
plt.title("Original Image")
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

plt.subplot(1, 2, 2)
plt.title("Clipped Image")
plt.imshow(cv2.cvtColor(clip, cv2.COLOR_BGR2RGB))

plt.show()