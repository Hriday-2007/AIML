import cv2
from cvzone.HandTrackingModule import HandDetector

detector = HandDetector(detectionCon=0.5,maxHands=2)

cam = cv2.VideoCapture(0)

cam.set(3, 640)
cam.set(4, 480)

while True:
    success, frame = cam.read()
    img = cv2.flip(frame,1)
    hand,img = detector.findHands(img)
    cv2.imshow('Livefeed',img)
    cv2.waitKey(1)