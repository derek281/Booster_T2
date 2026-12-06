# Booster T2 Robotics Project

## Overview

This repository contains two independent development projects
for the Booster T2 humanoid robot.

## 01. Original Booster T2 Project

Directory: [Booster_T2](./Booster_T2/)

Main development areas:

- Booster Robotics SDK integration
- Robot motion control
- ROS 2 integration
- Robot dashboard
- Sensor integration
- Camera perception
- Navigation and RTAB-Map
- Robot testing and validation

## 02. Booster T2 Simulation Project

Directory: [booster_t2_sim](./booster_t2_sim/)

Main development areas:

- Offline development environment
- ARM64 Docker configuration
- ROS 2 perception pipeline
- Virtual camera
- OCR text recognition
- YOLO object detection
- GPU inference optimization
- FP16 production configuration
- Automated CI and regression testing
- Offline production validation

## Repository Structure

    Booster_T2/
    |-- Booster_T2/
    |-- booster_t2_sim/
    `-- README.md

## Development Policy

- Maintain independent project environments.
- Preserve both projects' Git histories.
- Support offline installation and validation.
- Exclude generated build files and large dependencies.
- Verify software before physical robot deployment.

## Original Project Documentation

See [Original Booster T2 README](./Booster_T2/README.md).

## Simulation Project

See [Simulation Project](./booster_t2_sim/).

