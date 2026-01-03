import cv2
from ultralytics import YOLO

model = YOLO("yolo11n.pt")

# Open webcam
cap = cv2.VideoCapture(0)  # 0 for default camera

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Run inference on the frame
    results = model(frame, stream=True)  # Or model.track(frame) for tracking IDs

    # Annotate and display (results[0].plot() gives annotated frame)
    for result in results:
        annotated_frame = result.plot()  # Draws boxes, labels, etc.

    cv2.imshow("YOLO11 Real-time Detection", annotated_frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()