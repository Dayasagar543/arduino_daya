import cv2

faceCascade=cv2.CascadeClassifier("haarcascade_frontalcatface")
eyeCascade=cv2.CascadeClassifier("haarcascade_eye")

def draw_shape(image,classifier,scalefactor,minimumNeighbours,color,text):
    gray_img=cv2.cvtColor(image,cv2.COLOR_RGB2GRAY)
    features=classifier.detectMultiScale(grey_img,scalefactor,minimumNeighbours)
    cords=[]
    for(x,y,w,h) in features:
        cv2.rectangle(image,(x,y),(x+w,y+h),"blue",2)
        cv2.putText(image,text,(x,y-4),cv2.FONT_HERSHEY_SIMPLEX,0.8,color,1,LINE_AA)
        cords=[x,y,w,h]
    return cords,image

def detect_face(image,faceCascade):
    color={"red":{255,0,0},"green":(0,255,0),"blue":(0,0,255)}
    coords,img=draw_shape(img,faceCascade,1.1,10,color["red"],"face")
    return img


video_capture=cv2.VideoCapture(0)

while True:
    _,image=video_capture.read()
    image=detect_face(image,faceCascade)
    cv2.imshow("face_detection",image)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break
    


video_capture.release()
cv2.destroyAllWindows()