import cv2

img = cv2.imread("photo.jpeg")

cv2.namedWindow("Original Image", cv2.WINDOW_AUTOSIZE)
cv2.imshow("Original Image", img)

cv2.waitKey(0)
cv2.destroyAllWindows()