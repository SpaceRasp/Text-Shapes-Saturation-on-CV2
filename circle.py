import cv2

image = cv2.imread("Lesson 3/honey.jpg")

#   center coordinates
center_coordinates = (120, 50)

#radius of circle
radius = 20

#blue color in BGR
color = (255, 0, 0)
#>-1 will give e filled circle
#line thickness of 2 px
thickness = -2

#using cv2.circle() method
#draw a circle with blue line borders of thickness of 2 px
image = cv2.circle(image, center_coordinates, radius, color, thickness)

#displaying the image
cv2.imshow("Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()