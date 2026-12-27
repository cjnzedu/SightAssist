import cv2
import numpy as np

img = cv2.imread("astronaut.jpg")

print(f"Data Type {img.dtype}")
print(f"Shape {img.shape}")

height, width, channels = img.shape
print(f"Height {height} pixels")
print(f"Width {width} pixels")

resized_img = cv2.resize(img, None, fx=0.5, fy=0.5) 
cv2.imshow("Resized Image", resized_img)
img_grey = cv2.imread("astronaut.jpg", 0)
cv2.imshow("window", img_grey)
cv2.waitKey(0)
cv2.destroyAllWindows()
cropped_height = height - (height * 0.25)
cropped_width = width - (width * 0.25)

cropped_region = img_grey[(height * 0.25): cropped_height, (width * 0.25): cropped_width]
cv2.imshow("window2", cropped_region)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("C:/Users/cjnze/projects/SightAssist/data/images/cropped_astronaut.jpg", cropped_region)

img_copy = img.copy()
print(img_copy[0, 0])

print(f"Average Intensity {np.mean(img_grey):.2f}")
print(f"Min value {np.min(img_grey)}")
print(f"Max value {np.max(img_grey)}")
