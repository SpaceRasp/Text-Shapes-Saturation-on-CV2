

#importing cv2
import cv2
image = cv2.imread("Lesson 3/honey.jpg")

# font
font = cv2.FONT_HERSHEY_TRIPLEX
#origin
org = (80, 50)
#fontScale
fontScale = 1
#blue color in BGR
color = (255, 0, 0)
#line thickness of 2 px
thickness = 2
#using cv2.putText() method
image = cv2.putText(image, 'Avaneesh', org, font, fontScale, color, thickness, cv2.LINE_AA)

cv2.imshow('TextOnImage', image)
cv2.waitKey(0)
cv2.destroyAllWindows()