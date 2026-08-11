import cv2 
import os

# read path
img_path = os.path.join(".", "dataset", "Rose Dataset", "Pink", "aug_0_5764.jpg")
img = cv2.imread(img_path)

# write image
cv2.imwrite(os.path.join(".", "dataset", "Rose Dataset", "aug_0_5764_copy.jpg"), img)

#visualize image
cv2.imshow("image", img)
cv2.waitKey(0)
