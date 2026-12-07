#rgb to gray
import cv2
img=cv2.imread("photo.jpeg")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray Scale Image",gray)
cv2.waitKey(0)
cv2.destroyAllWindows()

#rgb to hsv
img=cv2.imread("photo.jpeg")
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
cv2.imshow("HSV Image",hsv)
cv2.waitKey(0)
cv2.destroyAllWindows()