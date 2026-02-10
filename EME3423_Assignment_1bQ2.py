import cv2
import numpy as np

capture = cv2.VideoCapture(0) #0 as the default connected camera

while True:
    _, ori = capture.read()

    blur = cv2.GaussianBlur(ori, (255,255),0)
    color = cv2.cvtColor(ori, cv2.COLOR_RGB2HSV)
    canny = cv2.Canny(ori,2.0, 3.0)

    cv2.imshow("Original", ori)
    cv2.imshow("Blur", blur)
    cv2.imshow("HSV", color)
    cv2.imshow("canny", canny)

    if cv2.waitKey(20) & 0xff == ord('q'):
        break

capture.release()
cv2.destroyAllWindows()