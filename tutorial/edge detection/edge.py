import cv2
import os
import numpy as np

img = cv2.imread(os.path.join(".", "dataset", "Rose Dataset", "Pink", "aug_0_5764.jpg"))
resize = cv2.resize(img,[480,720])

canny_img = cv2.Canny(resize, 100, 200)
img_edge_d = cv2.dilate(canny_img, np.ones((3,3), np.uint8))
img_edge_e = cv2.erode(img_edge_d, np.ones((3,3), np.uint8))

cv2.imshow("image", resize)
cv2.imshow("image_canny", canny_img)
cv2.imshow("image_dilated", img_edge_d)
cv2.imshow("image_eroded", img_edge_e)
cv2.waitKey(0)