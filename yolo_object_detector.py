from ultralytics import YOLO
import cv2

 
model = YOLO("yolov8n.pt")   

 
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame.")
        break

  
    results = model.predict(source=frame, show=True, conf=0.4)

    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()