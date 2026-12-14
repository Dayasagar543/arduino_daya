import cv2

faceCascade=cv2.CascadeClassifier("haarcascade_frontalcatface")
eyeCascade=cv2.CascadeClassifier("haarcascade_eye")


def draw_shape():
    pass


def detect_Face():
    pass
    
    
    




video_capture=cv2.VideoCapture(0)

while True:
    _,img=video_capture.read()
    cv2.imshow("face detection",img)
    if cv2.waitKey(1)& 0xFF ==ord('q'):
        break
    

video_capture.release()
cv2.destroyAllWindows()