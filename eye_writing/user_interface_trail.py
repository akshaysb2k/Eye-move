
import cv2



image = cv2.imread('light_on.png')
image = cv2.resize(image, (230, 230))
start_point = (5, 5)
end_point = (220, 220)
color = (255, 0, 0)
thickness = 2

# Using cv2.rectangle() method
# Draw a rectangle with blue line borders of thickness of 2 px
image = cv2.rectangle(image, start_point, end_point, color, thickness)
while(True):
# Displaying the image
    cv2.imshow('Home Automation', image)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
