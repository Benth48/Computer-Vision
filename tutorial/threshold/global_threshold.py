import cv2
import os

img = cv2.imread(os.path.join(".", "dataset", "bear.jpg"))
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret, thresh = cv2.threshold(img_gray, 55, 255, cv2.THRESH_BINARY)

blur = cv2.medianBlur(thresh, 9)
ret, thresh = cv2.threshold(blur, 55, 255, cv2.THRESH_BINARY)

cv2.imshow("image", img)
cv2.imshow("image_gray", img_gray)
cv2.imshow("image_threshold", thresh)
cv2.waitKey(0)