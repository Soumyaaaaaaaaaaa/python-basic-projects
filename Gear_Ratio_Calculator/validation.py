"""
validation.py
-------------
Provides validation checks for user inputs to enforce physical engineering limits
(e.g., fractional gear teeth are impossible).
"""

def validate_inputs(driver_text: str, driven_text: str, rpm_text: str):
    """
    Validates user input fields.
    Raises ValueError with descriptive messages if validation fails.
    
    Rules:
    - Fields cannot be empty.
    - Gear teeth must be positive, non-zero integers.
    - Motor RPM must be a positive, non-zero number (integer or decimal).
    """
    # 1. Check for empty inputs
    if not driver_text.strip() or not driven_text.strip() or not rpm_text.strip():
        raise ValueError("All fields are required. Please fill in all inputs.")

    # 2. Validate Driver Gear Teeth
    try:
        driver_teeth = float(driver_text)
        if not driver_teeth.is_integer():
            raise ValueError("Driver Gear Teeth must be an integer. Gears cannot have fractional teeth.")
        driver_teeth = int(driver_teeth)
    except ValueError as e:
        if "must be an integer" in str(e):
            raise
        raise ValueError("Driver Gear Teeth must be a valid integer.")
        
    if driver_teeth <= 0:
        raise ValueError("Driver Gear Teeth must be greater than zero.")

    # 3. Validate Driven Gear Teeth
    try:
        driven_teeth = float(driven_text)
        if not driven_teeth.is_integer():
            raise ValueError("Driven Gear Teeth must be an integer. Gears cannot have fractional teeth.")
        driven_teeth = int(driven_teeth)
    except ValueError as e:
        if "must be an integer" in str(e):
            raise
        raise ValueError("Driven Gear Teeth must be a valid integer.")
        
    if driven_teeth <= 0:
        raise ValueError("Driven Gear Teeth must be greater than zero.")

    # 4. Validate Motor Speed (RPM)
    try:
        motor_rpm = float(rpm_text)
    except ValueError:
        raise ValueError("Motor Speed (RPM) must be a valid numerical value.")
        
    if motor_rpm <= 0:
        raise ValueError("Motor Speed (RPM) must be greater than zero.")

    return driver_teeth, driven_teeth, motor_rpm
