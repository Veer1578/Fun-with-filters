import cv2
import numpy as np


def apply_color_filter(image, filter_type):
    '''Apply the specified color filter to the image'''
    # Create a copy of image to avoid modifying the orignal one
    filtered_image = image.copy()
    if filter_type == "red_tint":
        # Remove Blue and Green channels for red tint
        filtered_image[:, :, 1] = 0    # Green channel to 0
        filtered_image[:, :, 0] = 0    # Blue channel to 0
    elif filter_type == "blue_tint":
        # Remove Red and Green channels for red tint
        filtered_image[:, :, 1] = 0    # Green channel to 0
        filtered_image[:, :, 2] = 0    # Red channel to 0
    elif filter_type == "green_tint":
        # Remove Blue and Green channels for red tint
        filtered_image[:, :, 0] = 0    # Blue channel to 0
        filtered_image[:, :, 2] = 0    # Red channel to 0
    elif filter_type == "increase_red":
        # Increase intensity of red channel
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], 50)
    elif filter_type == "decrease_blue":
        # Decrease intensity of blue channel
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], 50)
    elif filter_type == "increase_green":
        filtered_image[:, :, 1] = cv2.add(filtered_image[:, :, 1], 50)
    elif filter_type == "decrease_red":
        filter_type[0, 0, 2] = cv2.subtract(filtered_image[:, :, 2], 50)
    return filtered_image


image = cv2.imread('BEST CAR.jpeg')
if image is None:
    print('Error! No image found')
else:
    filter_type = 'orignal'
    print("Press the given keys to apply the filters")
    print("r. Red Tint")
    print('b. Blue Tint')
    print("g. Green Tint")
    print("i. Increase Red Intensity")
    print("d. Decrease Blue Intensity")
    print("up_arrow. Increase Green Intensity")
    print("down_arrow. Decrease Red Intensity")
    print("q. Quit")

    while True:
        # Apply selected filter
        filtered_image = apply_color_filter(image, filter_type)
        # Display filtered image
        cv2.imshow('Filtered Image', filtered_image)
        # Wait for key press
        key = cv2.waitKey(0) & 0xFF

        # Map key presses for filter
        if key == ord('r'):
            filter_type = 'red_tint'
        elif key == ord('b'):
            filter_type = 'blue_tint'
        elif key == ord('g'):
            filter_type = 'green_tint'
        elif key == ord('i'):
            filter_type = 'increase_red'
        elif key == ord('d'):
            filter_type = 'decrease_blue'
        elif key == 2490368:
            filter_type = "increase_green"
        elif key == 2621440:
            filter_type = "decrease_red"
        elif key == ord('q'):
            print("Exiting...")
            break
        else:
            print("Invalid key!")
    cv2.destroyAllWindows()
