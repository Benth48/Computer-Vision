import cv2
import mediapipe as mp

# read image
img = cv2.imread("dataset/photo.jpg")
H, W, _ = img.shape

# detect face
mp_face_detection = mp.solutions.face_detection

with mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5) as face_detection:
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = face_detection.process(img_rgb)

    if results.detections:
        for detection in results.detections :
            detection_box = detection.location_data.relative_bounding_box

            xmin, ymin, w, h = detection_box.xmin, detection_box.ymin, detection_box.width, detection_box.height
            x1, y1, x2, y2 = int(xmin * W), int(ymin * H), int((xmin + w) * W), int((ymin + h) * H)

            # blur faces
            img[y1:y2, x1:x2] = cv2.blur(img[y1:y2, x1:x2], (50, 50))
    
# Save image
cv2.imwrite("dataset/photo_blurred.jpg", img)