# RoboSub Computer Vision

Computer Vision system for the RoboSub senior design project.

## Overview

The system uses OpenCV and YOLO26 for real-time object detection. 
It identifies objects, displays bounding boxes and confidence scores, 
and calculates their relative position within the camera frame.

## Current Progress

- Camera capture and object detection
- Bounding boxes and relative position
- Camera and model configuration
- Preliminary distance estimation functions
- ROS 2 camera and detection nodes (not yet tested)

## Future Work

- Test ROS 2 communication
- Deploy on the Jetson Orin
- Train a RoboSub-specific model
- Calibrate distance estimation
- Integrate with navigation