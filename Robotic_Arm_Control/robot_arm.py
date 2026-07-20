# robot_arm.py
# State machine and simulation logic for the robotic arm

from constants import (
    BASE_MIN, BASE_MAX, ARM_MIN, ARM_MAX,
    BASE_HOME, ARM_HOME, GRIPPER_HOME,
    BASE_STEP, ARM_STEP, ANIMATION_STEP
)

class RobotArm:
    def __init__(self):
        # Current angles (actual position of the drawing)
        self.current_base = BASE_HOME
        self.current_arm = ARM_HOME
        
        # Target angles (where the arm is animating towards)
        self.target_base = BASE_HOME
        self.target_arm = ARM_HOME
        
        # Gripper state
        self.gripper_open = GRIPPER_HOME
        
        # Warning flags
        self.warning_active = False
        self.warning_msg = ""
        self.info_msg = "System Ready. Use controls to operate."

    def rotate_base(self, direction):
        """
        Rotate base left (-1) or right (+1).
        Sets target and checks limits.
        """
        new_target = self.target_base + (direction * BASE_STEP)
        
        if new_target < BASE_MIN:
            self.target_base = BASE_MIN
            self.warning_active = True
            self.warning_msg = f"Limit reached! Base cannot rotate past {BASE_MIN}° (Left)."
        elif new_target > BASE_MAX:
            self.target_base = BASE_MAX
            self.warning_active = True
            self.warning_msg = f"Limit reached! Base cannot rotate past {BASE_MAX}° (Right)."
        else:
            self.target_base = new_target
            self.warning_active = False
            self.warning_msg = ""
            self.info_msg = f"Rotating base to {self.target_base}°..."

    def rotate_arm(self, direction):
        """
        Move arm down (-1) or up (+1).
        Sets target and checks limits.
        """
        new_target = self.target_arm + (direction * ARM_STEP)
        
        if new_target < ARM_MIN:
            self.target_arm = ARM_MIN
            self.warning_active = True
            self.warning_msg = f"Limit reached! Arm cannot move below {ARM_MIN}° (Horizontal)."
        elif new_target > ARM_MAX:
            self.target_arm = ARM_MAX
            self.warning_active = True
            self.warning_msg = f"Limit reached! Arm cannot move above {ARM_MAX}° (Vertical)."
        else:
            self.target_arm = new_target
            self.warning_active = False
            self.warning_msg = ""
            self.info_msg = f"Moving arm to {self.target_arm}°..."

    def set_gripper(self, open_state):
        """Set gripper state: True for Open, False for Closed."""
        if self.gripper_open != open_state:
            self.gripper_open = open_state
            self.warning_active = False
            self.warning_msg = ""
            state_str = "OPENED" if open_state else "CLOSED"
            self.info_msg = f"Gripper {state_str}."

    def go_home(self):
        """Smoothly return the arm to the home position."""
        self.target_base = BASE_HOME
        self.target_arm = ARM_HOME
        self.gripper_open = GRIPPER_HOME
        self.warning_active = False
        self.warning_msg = ""
        self.info_msg = "Returning to Home Position..."

    def reset(self):
        """Instantly reset all positions to home and clear status."""
        self.current_base = BASE_HOME
        self.current_arm = ARM_HOME
        self.target_base = BASE_HOME
        self.target_arm = ARM_HOME
        self.gripper_open = GRIPPER_HOME
        self.warning_active = False
        self.warning_msg = ""
        self.info_msg = "Simulator Reset Complete."

    def update_step(self):
        """
        Perform a single step of the interpolation animation.
        Returns True if the arm is still moving, False if it has arrived.
        """
        moving = False
        
        # Base interpolation
        if self.current_base != self.target_base:
            diff = self.target_base - self.current_base
            if abs(diff) <= ANIMATION_STEP:
                self.current_base = self.target_base
            else:
                # Add/subtract animation step
                step = ANIMATION_STEP if diff > 0 else -ANIMATION_STEP
                self.current_base += step
            moving = True
            
        # Arm interpolation
        if self.current_arm != self.target_arm:
            diff = self.target_arm - self.current_arm
            if abs(diff) <= ANIMATION_STEP:
                self.current_arm = self.target_arm
            else:
                step = ANIMATION_STEP if diff > 0 else -ANIMATION_STEP
                self.current_arm += step
            moving = True
            
        if not moving and "..." in self.info_msg:
            self.info_msg = "Target position reached."
            
        return moving
