import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("카메라 못 열었음")
    exit()

ret, frame = cap.read()
print("읽기 성공?", ret)
cap.release()
