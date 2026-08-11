import cv2
import os

img = cv2.imread(os.path.join(".", "dataset", "letter.jpg"))
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
adaptive_thresh = cv2.adaptiveThreshold(img_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21, 20)
ret, simple_thresh = cv2.threshold(img_gray, 55, 255, cv2.THRESH_BINARY)

cv2.imshow("image", img)
cv2.imshow("image_adaptive_threshold", adaptive_thresh)
cv2.imshow("image_simple_threshold", simple_thresh)
cv2.waitKey(0)