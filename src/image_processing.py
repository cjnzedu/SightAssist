import cv2
import numpy as np

def load_image(path):
	image = cv2.imread(path)
	if image is None:
		raise ValueError("Could not load Image")
	return image

def get_image_info(image):
    if image is None:
        raise ValueError("Invalid Image: Expected valid image")

    if image.ndim == 2:
        height, width = image.shape
        channels = 1
    elif image.ndim == 3:
        height, width, channels = image.shape
    else:
        raise ValueError(f"Unsupported image dimensions: {image.ndim}D")
    
    return {
        "height": height,
        "width": width,
        "channels": channels,
        "Data Type": image.dtype
    }

def preprocess_image(image):
    image = cv2.resize(image, (224, 224))
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    result = rgb_image.astype(np.float32) / 255.0
    return result

def analyze_brightness(image):
    if image.ndim == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    img_mean = np.round(np.mean(image), 2)
    img_min = np.min(image)
    img_max = np.max(image)
    img_std = np.round(np.std(image), 3)

    return {
        "Mean": img_mean,
        "Minimum": img_min,
        "Maximum":img_max,
        "Standard Deviation": img_std
    }

def display_image(image):
    cv2.imshow("window1", image)
    cv2.waitKey(0) # how long u want the image open. if set to 0, will be up indefinitely until a key is pressed
    cv2.destroyWindow("window1")

