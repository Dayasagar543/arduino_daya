import cv2

faceCascade=cv2.CascadeClassifier("haarcascade_frontalcatface")
eyeCascade=cv2.CascadeClassifier("haarcascade_eye")


def draw_shape(img,classifier,scale_factor,minNeighbour,color,text):
    grey_img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    features=classifier.detectMultiScale(grey_img,scale_factor,minNeighbour)
    cords=[]
    for(x,y,w,h) in features:
        cv2.rectangle(img,(x,y),(x+w,y+h),"blue",2)
        cv2.putText(img,text,(x,y-4),cv2.FONT_HERSHEY_SIMPLEX,0.8,"red",1,cv2.LINE_AA)
        cords=[x,y,w,h]
    return cords,img


def detect_Face(img,faceCascade):
    color={"red":(255,0,0),"green":(0,255,0),"blue":(0,0,255)}   
    coords,img=draw_shape(img,faceCascade,1.1,10,color["blue"],"face")
    return img
    
    
video_capture=cv2.VideoCapture(0)

while True:
    _,img=video_capture.read()
    img=detect_Face(img,faceCascade)
    cv2.imshow("face detection",img)
    if cv2.waitKey(1)& 0xFF ==ord('q'):
        break
    

video_capture.release()
cv2.destroyAllWindows()