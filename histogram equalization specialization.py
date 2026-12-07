
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read source and reference images
source = cv2.imread('pic2.jpg', 0)
reference = cv2.imread('pic3.jpg', 0)

if source is None or reference is None:
    print("Image not found!")
    exit()

# Calculate histogram 
src_hist, _ = np.histogram(source.flatten(), 256, [0, 256])
ref_hist, _ = np.histogram(reference.flatten(), 256, [0, 256])

# Calculate CDF (cumulative frequency)
src_cdf = np.cumsum(src_hist) / source.size
ref_cdf = np.cumsum(ref_hist) / reference.size

# Create intensity mapping
mapping = np.zeros(256, dtype=np.uint8)

for i in range(256):
    mapping[i] = np.argmin(np.abs(ref_cdf - src_cdf[i]))

# Apply mapping to source image
matched = mapping[source]

# Display images
plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.imshow(source, cmap='gray')
plt.title("Source Image")
plt.axis('off')

plt.subplot(2, 3, 2)
plt.imshow(reference, cmap='gray')
plt.title("Reference Image")
plt.axis('off')

plt.subplot(2, 3, 3)
plt.imshow(matched, cmap='gray')
plt.title("Matched Image")
plt.axis('off')

# Display histograms (pixel intensity vs frequency)
plt.subplot(2, 3, 4)
plt.hist(source.ravel(), 256, [0, 256])
plt.title("Source Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

plt.subplot(2, 3, 5)
plt.hist(reference.ravel(), 256, [0, 256])
plt.title("Reference Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

plt.subplot(2, 3, 6)
plt.hist(matched.ravel(), 256, [0, 256])
plt.title("Matched Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()
