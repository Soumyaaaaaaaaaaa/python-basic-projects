"""
utils.py
--------
Provides helper functions, specifically drawing methods for the Tkinter Canvas
to render the vector gear icon dynamically.
"""

import math

def draw_vector_gear(canvas, xc, yc, r_outer, r_inner, r_shaft, num_teeth, primary_color):
    """
    Draws a mechanical gear shape onto a Tkinter Canvas using vector mathematical coordinates.
    
    Parameters:
    - canvas: The Tkinter Canvas widget to draw on.
    - xc, yc: Coordinates of the center of the gear.
    - r_outer: Outer radius of the gear blank.
    - r_inner: Inner radius showing recess rim.
    - r_shaft: Radius of the center shaft borehole.
    - num_teeth: The number of gear teeth to draw.
    - primary_color: Background color to fill the recess rim.
    """
    # Clear canvas before drawing
    canvas.delete("all")

    # Tooth geometry
    tooth_height = r_outer * 0.25
    tooth_width_angle = (2 * math.pi / num_teeth) * 0.45
    
    # 1. Draw outer teeth (polygons extending from the main body)
    for i in range(num_teeth):
        angle = i * (2 * math.pi / num_teeth)
        
        # Base of tooth corners
        angle_base_left = angle - (2 * math.pi / num_teeth) * 0.22
        angle_base_right = angle + (2 * math.pi / num_teeth) * 0.22
        
        # Tip of tooth corners
        angle_tip_left = angle - tooth_width_angle / 2
        angle_tip_right = angle + tooth_width_angle / 2
        
        x1 = xc + r_outer * math.cos(angle_base_left)
        y1 = yc + r_outer * math.sin(angle_base_left)
        x2 = xc + (r_outer + tooth_height) * math.cos(angle_tip_left)
        y2 = yc + (r_outer + tooth_height) * math.sin(angle_tip_left)
        x3 = xc + (r_outer + tooth_height) * math.cos(angle_tip_right)
        y3 = yc + (r_outer + tooth_height) * math.sin(angle_tip_right)
        x4 = xc + r_outer * math.cos(angle_base_right)
        y4 = yc + r_outer * math.sin(angle_base_right)
        
        canvas.create_polygon(x1, y1, x2, y2, x3, y3, x4, y4, fill="#E2E8F0", outline="#FFFFFF", width=1)

    # 2. Draw solid outer circle representing main gear blanks
    canvas.create_oval(xc - r_outer, yc - r_outer, xc + r_outer, yc + r_outer, fill="#E2E8F0", outline="#FFFFFF", width=1)
    
    # 3. Draw inner rim accent to show recess
    canvas.create_oval(xc - r_inner, yc - r_inner, xc + r_inner, yc + r_inner, fill=primary_color, outline="#E2E8F0", width=1)
    
    # 4. Draw center shaft collar and borehole
    r_collar = r_shaft * 1.8
    canvas.create_oval(xc - r_collar, yc - r_collar, xc + r_collar, yc + r_collar, fill="#E2E8F0", outline="#FFFFFF", width=1)
    canvas.create_oval(xc - r_shaft, yc - r_shaft, xc + r_shaft, yc + r_shaft, fill=primary_color, outline="#FFFFFF", width=1)
