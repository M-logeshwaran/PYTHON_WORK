import cv2 as cv

import os
BASE = os.path.dirname(os.path.abspath(__file__))



# resize frame
def resize(Frame,scale):
    width = int(Frame.shape[1]*scale)
    height = int(Frame.shape[0]*scale)
    dimension = (width,height)

    return cv.resize(Frame,dimension,interpolation=cv.INTER_AREA)


# reading images
img = cv.imread(os.path.join(BASE, "image_videos_used", "black_lake.jpg"))
r_img = resize(img,0.15)
cv.imshow('black_lake',r_img)
cv.waitKey(0)


# reading video
capture = cv.VideoCapture(os.path.join(BASE, "image_videos_used", "zenitsu.mp4"))
while True:
    isTrue, Frame = capture.read()
    r_frame = resize(Frame,0.75)

    cv.imshow('ZENITSU_AURA',r_frame)

    if( cv.waitKey(20) & 0xFF == ord('d') ):
        break


capture.release()
cv.destroyAllWindows()
