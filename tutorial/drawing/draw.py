import cv2
import os

img = cv2.imread(os.path.join(".", "dataset", "whiteboard.jpg"))
print(img.shape)
# Line
cv2.line(img, (100, 100), (200, 200), (0, 255, 0), 3)

# Rectangle
cv2.rectangle(img, (300, 100), (400, 200), (255, 0, 0), -1)

# Circle
cv2.circle(img, (200, 100), 50, (0, 0, 255), 7)

# Text
cv2.putText(img, "Hello World", (300, 250), cv2.FONT_ITALIC, 1, (0, 0, 0), 2)

cv2.imshow("image", img)
cv2.waitKey(0)