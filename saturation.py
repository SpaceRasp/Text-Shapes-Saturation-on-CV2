import cv2

# 1.load the image
# (make sure to replace 'your_image.jpg' with the actual file path)
image_bgr = cv2.imread('Lesson 3/honey.jpg')

#check if the image loaded successfully
if image_bgr is None:
    print("Error: Could not read the image.")
else:
    # 2.convert BGR to HSV
    image_hsv = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2HSV)

    # 3.convert HSV back to BGR
    image_bgr_restored = cv2.cvtColor(image_hsv, cv2.COLOR_HSV2BGR)

    # 4.display the images to see the transformation
    cv2.imshow('Original Image (BGR)', image_bgr)
    cv2.imshow('HSV Image', image_hsv)
    cv2.imshow('Restored Image', image_bgr_restored)

    #wait for a key press and then close all windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()