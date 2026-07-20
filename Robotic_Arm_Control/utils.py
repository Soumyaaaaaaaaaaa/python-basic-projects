# utils.py
# Helper utility functions for coordinate calculations and trigonometry

import math

def degrees_to_radians(degrees):
    """Convert degrees to radians."""
    return math.radians(degrees)

def polar_to_cartesian(cx, cy, r, angle_deg):
    """
    Convert polar coordinates (r, angle) to Cartesian coordinates (x, y) 
    centered at (cx, cy) for the side-view elevation.
    0 degrees is horizontal (right), 90 degrees is straight UP.
    """
    rad = degrees_to_radians(angle_deg)
    x = cx + r * math.cos(rad)
    y = cy - r * math.sin(rad)  # Subtraction because canvas y-axis is inverted (0 at top)
    return x, y

def get_top_down_projection(cx, cy, r, base_angle_deg):
    """
    Calculate the endpoint of the base projection in the top-down view.
    0 degrees points straight forward/up (negative y-axis).
    Positive angles rotate clockwise (right), negative rotate counter-clockwise (left).
    """
    rad = degrees_to_radians(base_angle_deg)
    x = cx + r * math.sin(rad)
    y = cy - r * math.cos(rad)  # 0 deg points straight up
    return x, y

def get_gripper_geometry(wrist_x, wrist_y, arm_angle_deg, is_open, finger_length=20, open_span=22, closed_span=8):
    """
    Calculate the coordinates of the gripper fingers.
    Returns:
        A dictionary containing:
        - 'crossbar': (x1, y1, x2, y2)
        - 'left_finger': (x1, y1, x2, y2)
        - 'right_finger': (x1, y1, x2, y2)
    """
    rad = degrees_to_radians(arm_angle_deg)
    
    # Direction vectors
    # Forward along the arm
    dx = math.cos(rad)
    dy = -math.sin(rad)
    
    # Perpendicular to the arm
    px = math.sin(rad)
    py = math.cos(rad)
    
    # Span selection
    span = open_span if is_open else closed_span
    h_span = span / 2.0
    
    # Finger bases (wrist joints)
    x_bl = wrist_x - h_span * px
    y_bl = wrist_y - h_span * py
    
    x_br = wrist_x + h_span * px
    y_br = wrist_y + h_span * py
    
    # Finger tips
    x_tl = x_bl + finger_length * dx
    y_tl = y_bl + finger_length * dy
    
    x_tr = x_br + finger_length * dx
    y_tr = y_br + finger_length * dy
    
    return {
        "crossbar": (x_bl, y_bl, x_br, y_br),
        "left_finger": (x_bl, y_bl, x_tl, y_tl),
        "right_finger": (x_br, y_br, x_tr, y_tr)
    }

def format_angle(angle):
    """Format float angle for UI display."""
    return f"{angle:+.1f}°"
