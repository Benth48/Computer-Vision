import cv2

# read video
vid_path = r'.\dataset\Action Dataset\test\Basketball\v_Basketball_g01_c02.avi'
vid = cv2.VideoCapture(vid_path)

# visualize video
ret = True
while ret:
    ret, frame = vid.read()

    if ret:
        cv2.imshow("frame", frame)
        cv2.waitKey(16)

vid.release()
cv2.destroyAllWindows()