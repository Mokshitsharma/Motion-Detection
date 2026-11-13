<!-- readme-refresh 2026-11 -->
<div align="center">

# 🎥 Motion Detection

**Highlights moving objects in a webcam feed**

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /> <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" /> <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />

</div>

## ✨ Highlights

- MOG2 background subtraction
- Contours drawn around moving objects

<!-- body -->
Here is a README file for your motion detection project using background subtraction:

***

# Motion Detection Using Background Subtraction

This project implements a simple motion detection system using OpenCV. It processes a video file and highlights moving objects by detecting changes in the background.

## Features

- Reads video from a file for motion detection
- Uses OpenCV's MOG2 background subtractor to isolate moving objects
- Applies thresholds and contour detection to identify significant motion areas
- Draws bounding boxes around detected moving objects in the video frames
- Displays processed video in real time

## Requirements

- Python 3.x
- OpenCV (cv2)
- Numpy

## Installation

Install required libraries with:

```bash
pip install opencv-python numpy
```

## Usage

1. Modify the script to provide the correct path to the video file:

```python
cap = cv2.VideoCapture(r"C:\path\to\your\video.mp4")
```

2. Run the script:

```bash
python motion_detection.py
```

3. A window will open showing the video with motion areas highlighted by green rectangles.

4. Press the `q` key to exit the program.

## How It Works

- The MOG2 background subtractor creates a foreground mask by detecting changes between frames.
- Thresholding converts the mask to a binary image to enhance motion regions.
- Contours are detected from the binary mask.
- Small contours (noise) are ignored based on area.
- Bounding rectangles are drawn around significant contours on the original frame.
- Frames with highlighted motion are displayed continuously.

## Notes

- Adjust the `contourArea` threshold to filter out noise based on video conditions.
- Ensure the video file path is correct for the script to work.

## License

This project is open-source and available under the MIT License.

***

This README describes your motion detection project clearly with usage instructions and technical details. Let me know if customization is needed!

---

<div align="center"><sub>Built by <a href="https://github.com/Mokshitsharma">Mokshit Sharma</a> · <a href="https://mokshitsharma27.vercel.app/">Portfolio</a> · <a href="https://www.linkedin.com/in/mokshit-sharma-75b5ab305">LinkedIn</a></sub></div>
