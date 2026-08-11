import cv2

img = cv2.imread(r".\dataset\Rose Dataset\Pink\aug_0_5764.jpg")

resized_img = cv2.resize(img, (500, 500))

print("Original Dimensions : ", img.shape)
print("Resized Dimensions : ", resized_img.shape)
cv2.imshow("Original Image", img)
cv2.imshow("Resized Image", resized_img)
cv2.waitKey(0)

