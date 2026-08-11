import cv2

img_path = r".\dataset\Rose Dataset\Pink\aug_0_5764.jpg"
img = cv2.imread(img_path)
print ("Original Dimensions : ", img.shape)

img_cropped = img[1000:2000, 500:1000]
print ("Cropped Dimensions : ", img_cropped.shape)

cv2.imshow("Original Image", img)
cv2.imshow("Cropped Image", img_cropped)
cv2.waitKey(0)