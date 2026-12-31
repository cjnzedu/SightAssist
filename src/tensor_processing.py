import numpy as np
import torch
import image_processing as ip
from pathlib import Path
import cv2


def image_to_tensor(image):
    preprocessed_image = ip.preprocess_image(image)
    
    tensor_img =  torch.from_numpy(preprocessed_image)
    permuted_tensor = tensor_img.permute(2, 0, 1).unsqueeze(0)

    return permuted_tensor

def main():
    project_dir = Path(__file__).resolve().parent.parent
    image_path = str(project_dir / "data" / "images" / "astronaut.jpg")

    loaded_image = ip.load_image(image_path)
    img = image_to_tensor(loaded_image)

    print(f"Shape: {img.shape}")
    print(f"Data Type: {img.dtype}")
    print(f"Minimum: {img.min().item()}")
    print(f"Maximum: {img.max().item()}")


if __name__ == "__main__":
    main()