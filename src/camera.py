import cv2 as cv
import image_processing as ip
import time


def run_camera():
    cap = cv.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open Camera!")
        return

    outputs_per_second = 1
    interval = 1.0 / outputs_per_second
    last_output = 0.0
    brightness_threshold = 48
    text = "Low Light Detected"
    text2 = "Normal Lighting"
    position = (50, 50)                # (x, y) bottom-left corner of the text
    position2 = (50, 120)
    font = cv.FONT_HERSHEY_SIMPLEX    
    font_scale = 2.0                   # Font size multiplier
    color = (0, 0, 255)                # BGR format (Red)
    color2 = (0, 255, 0)
    thickness = 3                      # Line thickness in pixels
    low_light = False
    current_mean = 0.0

    while True:
        ret , frame = cap.read()
        if not ret:
            print("Can't receive frame (stream end?). Exiting ...")
            break
        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        display = cv.cvtColor(gray, cv.COLOR_GRAY2BGR)

        now = time.perf_counter()
        if now - last_output >= interval:
            frame_stats = ip.analyze_brightness(gray)
            low_light = frame_stats['Mean'] < brightness_threshold
            current_mean = frame_stats['Mean']
            if low_light:
                print("Low-Light Warning!")
            print(frame_stats)
            last_output = now

        if low_light:
            cv.putText(display, text, position, font, font_scale, color, thickness, cv.LINE_AA)
            cv.putText(display, f"Brightness: {current_mean:.2f}", position2, font, font_scale, color, thickness, cv.LINE_AA)
        else:
            cv.putText(display, text2, position, font, font_scale, color2, thickness, cv.LINE_AA)
            cv.putText(display, f"Brightness: {current_mean:.2f}", position2, font, font_scale, color2, thickness, cv.LINE_AA)

        cv.imshow("frame", display)
        if cv.waitKey(1) == ord('q'):
            break

    cap.release()
    cv.destroyAllWindows()

if __name__ == "__main__":
    run_camera()