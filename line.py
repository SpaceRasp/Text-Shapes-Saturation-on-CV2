
#draw a line on the image

#importing cv2
import cv2
image = cv2.imread("Lesson 3\honey.jpg")

#start coordinate, here (0, 0) represents the top left corner of image
start_point = (0, 0)
#end coordinate, here (250, 250) represents the bottom right corner of image
end_point = (250, 250)
#green color in BGR
color = (0, 255, 0)
#line thickness of 9 px
thickness = 9

#using cv2.line() method
#draw a diagonal green line with thickness of 9 px
image = cv2.line(image, start_point, end_point, color, thickness)

cv2.imshow("Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()