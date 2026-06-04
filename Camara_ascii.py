import cv2
import numpy as np

# 1. Define the ASCII character scale (from darkest to brightest)
ASCII_CHARS = "@#S%?*+;:,.. "

def pixel_to_ascii(pixel_value):
    """ Maps a grayscale value (0-255) to an ASCII character """
    num_chars = len(ASCII_CHARS)
    index = int((pixel_value / 255) * (num_chars - 1))
    return ASCII_CHARS[index]

def main():
    # 2. Initialize webcam capture
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Unable to access the webcam.")
        return

    # Create an OpenCV window with a fixed name
    window_name = "Final Project - Live ASCII Art"
    cv2.namedWindow(window_name)

    print("Locate the graphical window that has opened. Press 'q' or click 'X' to exit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error while receiving frame.")
            break

        # 3. Resize the original frame to a lower resolution
        ascii_width = 110
        ascii_height = int(ascii_width * (frame.shape[0] / frame.shape[1]))
        resized_frame = cv2.resize(frame, (ascii_width, ascii_height))

        # 4. Convert to grayscale
        gray_frame = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2GRAY)

        # 5. Enforce a fixed character grid
        x_spacing = 10   # Horizontal spacing per character
        y_spacing = 13   # Vertical spacing per line
        
        canvas_width = (ascii_width * x_spacing) + 10
        canvas_height = (ascii_height * y_spacing) + 10
        
        # Create a black canvas with the calculated dimensions
        output_image = np.zeros((canvas_height, canvas_width, 3), dtype=np.uint8)

        # OpenCV text settings
        font = cv2.FONT_HERSHEY_PLAIN
        font_scale = 0.8
        font_color = (0, 255, 0)
        line_thickness = 1

        # 6. ITERATE PIXEL BY PIXEL AND DRAW CHARACTER BY CHARACTER
        for i, row in enumerate(gray_frame):
            y_pos = (i * y_spacing) + y_spacing
            
            for j, pixel in enumerate(row):
                x_pos = (j * x_spacing) + 10
                char_to_draw = pixel_to_ascii(pixel)
                cv2.putText(
                    output_image,
                    char_to_draw,
                    (x_pos, y_pos),
                    font,
                    font_scale,
                    font_color,
                    line_thickness
                )

        # 7. Display the final ASCII image in the separate window
        cv2.imshow(window_name, output_image)

        # 8. Exit condition:
        # Detects either the 'q' key or if the user closes the window using 'X'
        # cv2.WND_PROP_VISIBLE checks whether the window is still visible.
        if cv2.waitKey(1) & 0xFF == ord('q') or cv2.getWindowProperty(
            window_name,
            cv2.WND_PROP_VISIBLE
        ) < 1:
            break

    # Release resources before exiting
    cap.release()
    cv2.destroyAllWindows()
    print("Program terminated successfully.")

if __name__ == '__main__':
    main()