# Task Planning for Mobile Robots in Multi-Robot Systems

![Project Overview](images/IDOGS_1.png)

## Overview

This repository contains the codebase and documentation for a multi-robot task planning system, developed for Unitree A1 quadruped robots (October 2024 – April 2025). The core of this project is a dynamic, modular Behavior-Tree framework designed for autonomous inspection and task execution across a fleet of robots. 

By leveraging the `ros_bt_py` library, this system enables:
- **Parallel Skill Execution:** Allowing multiple robots to perform concurrent tasks efficiently.
- **GUI-Based Task Assignment:** A custom PyQt5 interface for selecting and assigning tasks seamlessly.
- **Isolated Per-Robot Control:** Achieved through strict ROS namespaces, ensuring independent control and avoiding topic conflicts.

## Key Features

- **Reusable Behavior Tree Subtrees:** Custom nodes and BT subtrees are designed as modular "robot skills." These include:
  - Navigation to specific target locations.
  - Visual inspection (e.g., socket detection using onboard cameras).
  - This architecture enables true plug-and-play task composition.
- **Multi-Robot Localization:** Integrated with Cartographer via gRPC for robust, distributed mapping and localization.
- **Real-World Validation:** Fully validated in indoor environments using Unitree A1 quadruped robots, demonstrating high scalability and robustness.

## Repository Structure

- `tutorial_behaviors/`: Contains the core logic. This includes the custom Behavior Tree nodes (e.g., `move_to_goal.py`), subtrees developed using `ros_bt_py`, and the custom PyQt5 GUI application for task selection and assignment.
- `project_report/`: Comprehensive documentation of the system architecture, methodology, implementation details, and evaluation results.
- `project_presentation/`: Slide deck summarizing the project's goals, framework design, and outcomes.
- `images/`: Contains diagrams and media related to the project.

*Note: The core ROS1 navigation stack and the specific Cartographer configurations used on the real quadruped robots are maintained in separate repositories corresponding to the hardware setup.*

## Technologies Used

- **ROS 1** (Robot Operating System)
- **Python**
- **ros_bt_py** (Behavior Tree framework)
- **PyQt5** (Graphical User Interface)
- **Cartographer gRPC** (Multi-robot localization)