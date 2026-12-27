import image_processing
import pathlib

def main():
    project_dir = pathlib.Path(__file__).resolve().parent.parent
    
    image_names = ["astronaut.jpg", "basketball.jpg", "car.jpg"]

    for name in image_names:
        image_path = str(project_dir / "data" / "images" / name)

        img = image_processing.load_image(image_path)
        print(f"Info {name}: {image_processing.get_image_info(img)}")
        processed = image_processing.preprocess_image(img)
        print(processed.shape, processed.dtype, processed.min(), processed.max())
        print(f"Image {name}: {image_processing.analyze_brightness(img)}")
        image_processing.display_image(img)


if __name__ == "__main__":
    main()