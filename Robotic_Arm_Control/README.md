# Robotic Arm Control Simulator

A clean, modern, and educational desktop application built with Python and Tkinter for simulating the basic kinematics and control of an industrial robotic arm. Designed for a Mechanical/Mechatronics Engineering portfolio.

## Features
- **Dual Viewport Simulation**: Real-time rendering of both Top-Down (Base Rotation) and Side Elevation (Arm Angle) planar projections.
- **Smooth Animation**: Interpolated step animations provide fluid, realistic movement.
- **Safety Interlocks**: Built-in joint limit enforcement with visual and textual warnings.
- **Engineering Aesthetics**: Modern UI utilizing a professional Navy Blue, Steel Gray, and White palette with drafting-style canvas grids.
- **End Effector Control**: Simulated gripper actuation (Open/Close).
- **Keyboard Shortcuts**: Convenient control via arrow keys, spacebar, and hotkeys.

## File Structure
- `main.py`: Application entry point.
- `robot_arm.py`: Core simulation logic and state management.
- `gui.py`: Tkinter-based user interface, telemetry, and rendering engine.
- `utils.py`: Kinematics, trigonometry, and projection helpers.
- `constants.py`: Global configuration for colors, UI geometry, bounds, and timings.

## Requirements
- Python 3.x
- Tkinter (included in Python standard library)

## Usage
Run the simulator from the command line:
```bash
python main.py
```

### Controls
**UI Buttons**:
- Use the **TEACH PENDANT INTERFACE** buttons to jog the robot arm.
- Click `Home Position` to reset to the default safe position smoothly.
- Click `Emergency Reset` to instantly zero the servos and clear warnings.

**Keyboard Shortcuts**:
- **Base Rotation**: `Left Arrow` / `Right Arrow`
- **Arm Elevation**: `Up Arrow` / `Down Arrow`
- **Gripper**: `Spacebar` (Toggle Open/Closed)
- **Home**: `H`
- **Reset**: `R`

## License
Created for academic portfolio demonstration.
