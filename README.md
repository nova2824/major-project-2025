# Vision-Based Lane Detection Using Machine Learning

<p align="center">
  <<img width="1536" height="1024" alt="YOLOP" src="https://github.com/user-attachments/assets/1209496a-9333-410b-832b-029b37a3b222" alt="Project Banner" width="100%">>
</p>

---

## 📖 Overview

Vision-Based Lane Detection Using Machine Learning is a computer vision system that performs **lane line segmentation**, **drivable-area segmentation**, and **object detection** using the **YOLOP (You Only Look Once for Panoptic Driving Perception)** model.

The project processes road videos captured from smartphone edge devices and enhances them using computer vision preprocessing techniques before inference. These enhancements improve robustness under challenging driving conditions such as low-light environments, shadows, poor-quality footage, and partially visible lane markings.

The complete pipeline consists of:

- Smartphone video acquisition
- Image preprocessing
- YOLOP inference
- Visualization
- Performance evaluation

---

# ✨ Features

- Lane Line Segmentation
- Drivable Area Segmentation
- Object Detection
- Computer Vision Enhancement Pipeline
- Performance Evaluation Framework
- Smartphone Edge Device Video Processing

---

# 🛠 Tech Stack

Code Editor: Notepad++
 
 Language:  Python 3.10 
 
 Framework: PyTorch 
 
 Computer Vision: OpenCV 
 
 Model: YOLOP 
 
 Libraries: NumPy, Matplotlib, Scikit-Image

---

# 📦 Installation

## Clone Repository

```bash
git clone https://github.com/nova2824/Lane-Detection-for-Indian-Roads-using-YOLOP.git
cd Lane-Detection-for-Indian-Roads-using-YOLOP

python -m venv venv
venv\Scripts\activate
source venv/bin/activate
pip install -r requirements.txt
```

| Component  | Version         |
| ---------- | --------------- |
| Python     | 3.10.x          |
| PyTorch    | 2.x             |
| CUDA       | 11.8 (Optional) |
| OpenCV     | 4.x             |
| NumPy      | Latest          |
| Matplotlib | Latest          |

Official Downloads

Python → https://www.python.org/downloads/

PyTorch → https://pytorch.org/get-started/locally/

CUDA → https://developer.nvidia.com/cuda-downloads

OpenCV → https://opencv.org/releases/

Run inference

```
python tools/demo.py --source input_video.mp4
```
Save output
```
python tools/demo.py --source input_video.mp4 --output output.mp4
```
Evaluate results
```
python evaluate_lane_video.py
```
The evaluation pipeline generates:

per_frame_metrics.csv
summary_metrics.json
summary_table.csv
temporal_iou.png
detection_ratio.png

SYSTEM ARCHITECTURE

<img width="366" height="561" alt="seg output drawio" src="https://github.com/user-attachments/assets/bc428bb3-4868-4569-a77a-e70b1488b364" />


Lane Detection
The preprocessing pipeline improves frame quality before inference, enabling more reliable lane segmentation under low-light and shadowed road conditions.
<img width="1000" height="400" alt="detection_ratio" src="https://github.com/user-attachments/assets/bfec9079-2f48-4f4b-8207-6561f42bc83c" />
The detection ratio represents the proportion of lane pixels successfully identified in each frame.
Evaluated 6,188 frames.
Median lane detection ratio: 50.64%.
Most frames remain between 0.4–0.6, indicating stable lane detection.
Temporary drops correspond to challenging road conditions such as occlusions, poor lighting, or missing lane markings.
<img width="1000" height="400" alt="temporal_iou" src="https://github.com/user-attachments/assets/42d5464e-9522-4709-82d0-8997172336c9" />
Temporal IoU measures segmentation consistency between consecutive frames.
Temporal IoU remains close to 0.9 for the majority of the sequence.
High Temporal IoU indicates smooth and stable lane predictions without significant frame-to-frame fluctuations.
Short dips correspond to abrupt scene changes or difficult driving conditions.

metric.csv file [per_frame_metrics.csv](https://github.com/user-attachments/files/29321352/per_frame_metrics.csv)

Smmary table.[summary_table.csv](https://github.com/user-attachments/files/29321364/summary_table.csv)

Performance Summary

<img width="848" height="478" alt="frame_000002" src="https://github.com/user-attachments/assets/1d243a6f-fef7-4d95-9c16-c090b8d9be19" />
<img width="848" height="478" alt="frame_000100" src="https://github.com/user-attachments/assets/c7cc0073-1f98-47aa-8459-7ecd3b1fdedd" />
<img width="848" height="478" alt="frame_000500" src="https://github.com/user-attachments/assets/a75953e6-bb45-43ac-afa2-9a663d74ab05" />


Metric	Value

Frames Evaluated	6,188

Video FPS	30 FPS

Median Detection Ratio	50.64%

Average Predicted Lane Pixels	49,491

