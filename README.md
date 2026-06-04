# Live ASCII Video Converter

Welcome! This project is a real-time video converter that captures your webcam feed and instantly transforms it into **dynamic ASCII art**. The result is displayed in a standalone graphical window with a retro *Matrix*-style aesthetic (green characters on a black background).

Originally developed as the final project for **Stanford Code in Place**.

## 🚀 Features

* **Real-time processing:** Smooth frame-by-frame capture and rendering.
* **Perfect character grid alignment:** Pixel-level spacing adjustments prevent distortion of narrow characters such as periods and commas.
* **Interactive window:** Easily exit the application using the `q` key or the window close button (`X`).
* **Dynamic canvas:** The output window automatically adjusts its size according to the webcam resolution.

---

## 🛠️ Requirements and Installation

To run this project locally, you need **Python 3** and the required dependencies installed.

1. Clone this repository or download the source code:

```bash
git clone https://github.com/camiloalegre/live-ascii-video-converter.git
cd live-ascii-video-converter
```

2. Install the required libraries using the requirements file:

```bash
pip install -r requirements.txt
```

3. Run the main script:

```bash
python Camara_ascii.py
```

# 🧠 Code Logic and Architecture

The program operates as a sequential processing pipeline applied continuously to each frame captured by the webcam. The logic is divided into the following main components:

## 1. Brightness-to-ASCII Character Mapping

The brightness spectrum is managed through the `pixel_to_ascii()` function. We define a string of characters ordered by their visual density (from the dense `@` character to the empty space `" "`):

```python
ASCII_CHARS = "@#S%?*+;:,.. "
```

The function takes a grayscale pixel value (0–255) and calculates the corresponding index within the character set proportionally.

## 2. Resolution Reduction and Grayscale Conversion

Webcams typically capture images at high resolutions (e.g., 1920×1080). Since rendering millions of characters simultaneously would be computationally expensive, each frame is resized to a fixed width of 110 columns while preserving its original aspect ratio (`ascii_height`).

Color information is then removed by converting the frame to grayscale using:

```python
cv2.COLOR_BGR2GRAY
```

This produces matrices containing only brightness values.

## 3. Dynamic Canvas and Character Spacing Solution

Standard digital fonts do not assign the same physical width to every character. For example, a period `.` occupies less space than a symbol such as `%`. Rendering entire text lines directly would cause the image to compress and distort.

To solve this problem, the code implements a fixed character grid:

* Each character occupies a cell measuring 10 pixels wide by 13 pixels high.
* The output window size (`output_image`) is calculated by multiplying the number of characters by these fixed cell dimensions.
* Using nested `for` loops, the program traverses each grayscale pixel and calculates its exact screen coordinates `(X, Y)`:

$$
x_{pos} = (j \times x_{spacing}) + 10
$$

$$
y_{pos} = (i \times y_{spacing}) + y_{spacing}
$$

* Each character is drawn independently using `cv2.putText()`, ensuring perfect visual symmetry.

## 4. Lifecycle Management and Resource Cleanup

The application runs inside the following loop:

```python
while True
```

During each iteration, two safe exit conditions are evaluated:

1. The user presses the `q` key while the window is focused.
2. The user clicks the window close button (`X`), detected through OpenCV's window visibility property:

```python
cv2.getWindowProperty()
```

When the application exits, all OpenCV windows are destroyed and the webcam resource is released to prevent it from remaining active in the background.

# 🎨 Customization

If you would like to experiment with the visual design, you can modify the following parameters in the `main()` section.

## Text Color

Modify the tuple:

```python
font_color = (0, 255, 0)
```

using the BGR (*Blue, Green, Red*) color format.

Examples:

```python
(255, 255, 255)  # White
(0, 140, 255)    # Retro amber
```

## Window Size

Modify:

```python
ascii_width
```

to increase or decrease the number of text columns processed and displayed.
