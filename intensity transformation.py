#1 image negative

import cv2
import numpy as np

img = cv2.imread("pic2.jpg")

if img is None:
    print("Image not found")
    exit()

negative = 255 - img

cv2.imshow("Original Image", img)
cv2.imshow("Negative Image", negative)

cv2.waitKey(0)
cv2.destroyAllWindows()
#2.log transformation
import cv2
import numpy as np

img = cv2.imread("photo.jpeg",0)

c = 255 / np.log(1 + np.max(img))

log_image = c * np.log(1 + img)

log_image = np.uint8(log_image)

cv2.imshow("Original Image", img)
cv2.imshow("Log Transformed Image", log_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
#3.gamma transformation

#log transform=s=c*log(1+r)
#gamma transform=s=c*(normalized i/p pixels)**(gamma value)
import cv2
import numpy as np

img = cv2.imread("photo.jpeg", 0)

gamma=0.5
normalized=img/255.0 #convert range 0-255 to 0 to 1
g_image=np.power(normalized,gamma)
g_image=np.uint8(g_image*255)
cv2.imshow("Gamma Transformation",g_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
 
#4.contrast transformation
import cv2
import numpy as np

img = cv2.imread("pic2.jpg", 0)

rmin = np.min(img)
rmax = np.max(img)

result = ((img - rmin) / (rmax - rmin) * 255)

result = np.uint8(result)

cv2.imshow("Original", img)
cv2.imshow("Contrast Stretching", result)

cv2.waitKey(0)
cv2.destroyAllWindows()

#bit plane
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('pic2.jpg', 0)

if img is None:
    print("Image not found")
    exit()

img = np.uint8(img)

# Extract bit plane 7
bit = (img >> 7) & 1

plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title('Original Image')

plt.subplot(1, 2, 2)
plt.imshow(bit * 255, cmap='gray')
plt.title('Bit Plane 7')

plt.show()