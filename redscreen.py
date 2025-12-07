import cv2
import numpy as np
import time

video = cv2.VideoCapture("C:/Open CV/codingvideo3.mp4")
time.sleep(1)

bg = None

for i in range(60):
    boolean,frame = video.read()
    if boolean == False:
        print("Frame can't be read, will be skipped")
        continue
    if boolean == True:
        bg = frame
        #print(boolean)
#print("Bg stored")
#video.release()

bg = np.flip(bg, axis = 1)
bg = cv2.resize(bg, (352, 640))

while True:
    #print("video reading")
    boolean, frame = video.read()
    #print(boolean)
    if boolean == False:
        break
    if boolean == True:
        #print("Boolean is true")
        frame = cv2.resize(frame, (352,640))
        frame = np.flip(frame, axis = 1)
        img = frame
        print(frame.shape)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        lower_red = np.array([0,120,40])
        upper_red = np.array([100,255,255])
        mask1 = cv2.inRange(frame,lower_red,upper_red)
        lower_red1 = np.array([170,40,40])
        upper_red1 = np.array([180,255,255])
        mask2 = cv2.inRange(frame, lower_red1, upper_red1)
        mask = mask1+mask2
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3,3),np.uint8), iterations=1)
        mask2 = cv2.bitwise_not(mask)
        result1 = cv2.bitwise_and(bg, bg,mask = mask)
        result2 = cv2.bitwise_and(img, img,mask = mask2)
        result = cv2.addWeighted(result1, 1, result2, 1,0)
        cv2.imshow("result", result)

        key = cv2.waitKey(10)
        if key == 27:
            break
    

