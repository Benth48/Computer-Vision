import cv2
from PIL import Image
import numpy as np
from utils import get_limits

cap = cv2.VideoCapture(0)
color = {'yellow': [0, 255, 255], 'red': [0, 0, 255], 'green': [0, 255, 0], 'blue': [255, 0, 0]}
while True :
    ret, frame = cap.read()

    img_hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    for c in color:
        lower_limit, upper_limit = get_limits(color[c])
        mask = cv2.inRange(img_hsv, lower_limit, upper_limit)
        if cv2.countNonZero(mask) > 500 :
            mask_ = Image.fromarray(mask)
            bbox = mask_.getbbox()
            if bbox is not None :
                x1, y1, x2, y2 = bbox
                frame = cv2.rectangle(frame, (x1, y1), (x2, y2), color[c], 2)
                frame = cv2.putText(frame, f"{c} :", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color[c], 2)
    
    cv2.imshow("frame", frame)
    if cv2.waitKey(1) & 0xFF == ord('q') :
        break

cap.release()
cv2.destroyAllWindows()