import cv2
import mediapipe
import pyautogui as pg
import time

has=mediapipe.solutions.hands
hans=has.Hands()

cap= cv2.VideoCapture(0)

mpd=mediapipe.solutions.drawing_utils
while True:
  success, img= cap.read()
  imgRGB=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
  resuls=hans.process(imgRGB)


  #mhl=hans.


  if resuls.multi_hand_landmarks:
    for handLms in resuls.multi_hand_landmarks:

      mpd.draw_landmarks(img,handLms, has.HAND_CONNECTIONS)

      if handLms.landmark[8].x>0.6:
        pg.press("a")
        #time.sleep(0.4)

      if handLms.landmark[8].y>0.6:
        pg.press("s")
        #time.sleep(0.4)

      if handLms.landmark[8].x<0.4:
        pg.press("d")
        #time.sleep(0.4)

      if handLms.landmark[8].y<0.4:
        pg.press('w')
        #time.sleep(0.4)

  cv2.imshow("Image", img)
  cv2.waitKey(1)


'''


'''