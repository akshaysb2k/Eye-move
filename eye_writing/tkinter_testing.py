



from PIL import Image
from numpy import asarray
import numpy as np
import cv2
# # convert image to numpy array
image = cv2.imread('help_me.jpg.png')
image = cv2.resize(image, (300, 300))

image2 = cv2.imread('water.jpg')
image2 = cv2.resize(image2, (300, 300))

data = asarray(image)
data1 = asarray(image2)
# create Pillow image
image3 = Image.fromarray(data)
image3.save('new_help.png')

image4 = Image.fromarray(data1)
image4.save('new_medicine.png')


