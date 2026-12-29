import cv2

faceCascade=cv2.CascadeClassifier("haarcascade_frontalcatface")
eyeCascade=cv2.CascadeClassifier("haarcascade_eye")



def draw_shape(image,classifier,scalefactor,minimumNeighbours,color,text):
    grey_image=cv2.cvtColor(image,cv2.COLOR_RGB2GRAY)
    features=classifier.detectMultiScale(grey_image,scalefactor,minimumNeighbours)

    cords=[]
    for(x,y,w,h) in features:
        cv2.rectangle(image,(x,y),(x+w,y+h),"blue",2)
        cv2.putText(image,text,(x,y-4),cv2.FONT_HERSHEY_SIMPLEX,0.8,color,1,LINE_AA)
        cords[x,y,w,h]
    return cords

def detect_face(image,faceCascade,eyeCascade): 
    color={"red":(255,0,0),"green":(0,255,0),"blue":(0,0,255)}
    cords=draw_shape(image,faceCascade,1.1,10,color["blue"],"face")
    if len(cords)==4:
        region_of_intrest_image=image[cords[1]:cords[1]+cords[3],cords[0]:cords[0]+cords[2]]
        cords=draw_shape(region_of_intrest_image,eyeCascade,1.1,14,color["blue"],"eyes")
    return image



video_capture=cv2.VideoCapture(0)

while True:
    _,image=video_capture.read()
    image=detect_face(image,faceCascade,eyeCascade)
    cv2.imshow("face detected",image)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break



video_capture.release()
cv2.destroyAllWindows()