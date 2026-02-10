import cv2
import numpy as np

capture = cv2.VideoCapture(0)

while True:
    _,ori = capture.read()

    img2 = cv2.flip(ori,1)
    img3 = cv2.flip(ori,0)
    img4 = cv2.flip(img2,0)

    com1 = np.concatenate((ori,img2),1)
    com2 = np.concatenate((img3,img4),1)
    fin = np.concatenate((com1,com2),0)

    cv2.imshow("q3",fin)

    if cv2.waitKey(20) & 0xff == ord('q'):
        break

capture.release()
cv2.destroyAllWindows()