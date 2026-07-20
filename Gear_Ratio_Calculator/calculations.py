"""
calculations.py
---------------
Houses the core engineering logic for calculations:
1. Gear Ratio (driven teeth / driver teeth)
2. Output RPM (motor speed / gear ratio)
3. System classification (Speed Reduction, Speed Increase, or 1:1 Direct Drive)
"""

def calculate_gear_ratio(driver_teeth: int, driven_teeth: int) -> float:
    """
    Calculates the Gear Ratio (GR) of the system.
    Formula: GR = Driven Teeth / Driver Teeth
    """
    if driver_teeth == 0:
        raise ZeroDivisionError("Driver teeth cannot be zero.")
    return driven_teeth / driver_teeth

def calculate_output_rpm(motor_rpm: float, gear_ratio: float) -> float:
    """
    Calculates the output shaft rotational speed (RPM).
    Formula: Output RPM = Motor RPM / Gear Ratio
    """
    if gear_ratio == 0:
        raise ZeroDivisionError("Gear ratio cannot be zero.")
    return motor_rpm / gear_ratio

def determine_system_behavior(gear_ratio: float) -> str:
    """
    Categorizes the gear train behavior based on the gear ratio.
    - GR > 1: Speed Reduction (Torque increases)
    - GR < 1: Speed Increase (Torque decreases)
    - GR = 1: 1:1 Ratio (Direct Drive)
    """
    if gear_ratio > 1.0:
        return "Speed Reduction (Torque Increases)"
    elif gear_ratio < 1.0:
        return "Speed Increase (Torque Decreases)"
    else:
        return "1:1 Ratio (Direct Drive - Same Speed & Torque)"
