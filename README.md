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

## Problem statement

Home and shop owners want to know when something moves in front of a camera, without paying for a commercial
CCTV analytics service.

## Solution

A Python script that learns the still background of a webcam scene and highlights anything that moves, using
OpenCV's background subtraction.

## Features

- Live webcam feed with moving objects boxed.
- Ignores small changes (contours under 500 px) to cut noise.
- Shows the foreground mask next to the video.

## Architecture

```
Webcam frame -> MOG2 background subtractor -> foreground mask -> threshold (200)
  -> contours -> drop small areas -> bounding boxes on the frame
```

## Tech stack

Python, OpenCV, NumPy.

## Setup

```bash
pip install opencv-python numpy
python motiondetection.py      # press q to quit
```

## Results

Moving people and objects are boxed live on a laptop webcam, while the still background is ignored.

## Limitations and future work

- Lighting changes and camera shake show up as motion.
- No alerts or recording yet; next step is saving clips and sending a notification when motion starts.

---

<div align="center"><sub>Built by <a href="https://github.com/Mokshitsharma">Mokshit Sharma</a> · <a href="https://mokshitsharma27.vercel.app/">Portfolio</a> · <a href="https://www.linkedin.com/in/mokshit-sharma-75b5ab305">LinkedIn</a></sub></div>

<!-- 8-layer --><!-- 8-layer-body -->
