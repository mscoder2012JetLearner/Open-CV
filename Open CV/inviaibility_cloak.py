import cv2
import numpy as np
video=cv2.VideoCapture(r"C:\Users\maxsc\Open CV\images\newvidims\video.mp4",)
for i in range(60):
    bv,frame=video.read()
    if bv==True:
        storebg=frame
        print(storebg)
storebg=np.flip(storebg,1)
while video.isOpened():
    bv,frame=video.read()
    if bv==True:
        frame=np.flip(frame,1)
        cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
