import os
import cv2

img = cv2.imread(os.path.join(".", "dataset", "Rose Dataset", "Pink", "aug_0_5764.jpg"))
img_resize = cv2.resize(img,[480,720])

img_gray = cv2.cvtColor(img_resize, cv2.COLOR_BGR2GRAY)
img_rgb = cv2.cvtColor(img_resize, cv2.COLOR_BGR2RGB)
img_hsv = cv2.cvtColor(img_resize, cv2.COLOR_BGR2HSV)
print("Gray dimension", img_resize.shape)
cv2.imshow("image", img_resize)
cv2.imshow("image_gray", img_gray)
cv2.imshow("image_hsv", img_hsv)
cv2.imshow("image_rgb", img_rgb)
cv2.waitKey(0)