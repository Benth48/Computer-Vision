import cv2
import os

# img = cv2.imread(os.path.join(".", "dataset", "Rose Dataset", "Pink", "aug_0_5764.jpg"))
img = cv2.imread(os.path.join(".", "dataset", "image-salt-pepper.jpg"))
#resize = cv2.resize(img,[480,720])
blur1 = cv2.blur(img, (5, 5))
gaus_blur1 = cv2.GaussianBlur(img, (5, 5), 3)
median_blur1 = cv2.medianBlur(img, 5)


cv2.imshow("image", img)
cv2.imshow("image_blur_1", blur1)
cv2.imshow("image_gaussian_blur_1", gaus_blur1)
cv2.imshow("image_median_blur_1", median_blur1)
cv2.waitKey(0)