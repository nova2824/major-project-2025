import cv2

# Replace this path with the actual path to your output video
video_path = 'output/source.mp4'

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error opening video file.")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("YOLOP Output", frame)

    # Press 'q' to quit early
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
