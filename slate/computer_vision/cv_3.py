import cv2

faceCascade=cv2.CascadeClassifier("haarcascade_frontalcatface")
eyeCascade=cv2.CascadeClassifier("haarcascade_eye")



def draw_shape(image,classifier,scalefactor,minimumNeighbours,color,text):
    grey_image=cv2.cvtColor(image,cv2.COLOR_RGB2GRAY)
    features=classifier.detectMultiScale(grey_image,scalefactor,minimumNeighbours)
    cords=[]
    for(x,y,w,h) in features:
        cords[x,y,w,h]

    pass

def detect_face(image,faceCascade):
    pass



video_capture=cv2.VideoCapture(0)

while True:
    _,image=video_capture.read()
    cv2.imshow("face detected",image)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break



video_capture.release()
cv2.destroyAllWindows()