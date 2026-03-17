#draw a rectangle on the image

import cv2
image = cv2.imread("Lesson 3/honey.jpg")

#start coordinate, here (5, 5) represents the top left corner of rectangle
start_point = (5, 5)
#ending coordinate, here (220, 220) represents the bottom right corner of rectangle
end_point = (220, 220)
#blue color in bgr
color = (255, 0, 0)
#line thickness of 2 px
thickness = -2

#using cv2.rectangle() method
#draw a rectangle with blue line borders of thickness of 2 px
image = cv2.rectangle(image, start_point, end_point, color, thickness)

cv2.imshow("Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()