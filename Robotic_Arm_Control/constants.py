# constants.py
# Constants and configurations for the Robotic Arm Control Simulator

# Window settings
WINDOW_TITLE = "Robotic Arm Control Simulator"
WINDOW_WIDTH = 950
WINDOW_HEIGHT = 650

# Modern styling - Navy Blue, Steel Gray, and White palette
COLOR_NAVY_DARK = "#0F1E36"    # Header background
COLOR_NAVY_LIGHT = "#1A2B4C"   # Display / Panel headers
COLOR_STEEL_DARK = "#4A5D6E"   # Primary control elements / outlines
COLOR_STEEL_LIGHT = "#708090"  # Grid lines, labels
COLOR_BG_LIGHT = "#F5F7FA"     # Main window background
COLOR_CARD_BG = "#FFFFFF"      # Widget container backgrounds
COLOR_TEXT_DARK = "#1C2D3D"    # Body text
COLOR_TEXT_LIGHT = "#FFFFFF"   # Header text
COLOR_ACCENT = "#00A8CC"       # Active state, highlights
COLOR_WARNING = "#D9534F"      # Limit exceeded warning color
COLOR_WARNING_BG = "#FDF2F2"   # Warning label background
COLOR_BORDER = "#E2E8F0"       # Border divider line

# Robotic Arm Joint Limits
BASE_MIN = -90.0   # Degrees (Left limit)
BASE_MAX = 90.0    # Degrees (Right limit)
ARM_MIN = 0.0      # Degrees (Down limit, horizontal)
ARM_MAX = 90.0     # Degrees (Up limit, vertical)

# Default Home Positions
BASE_HOME = 0.0
ARM_HOME = 45.0
GRIPPER_HOME = False  # False means Closed, True means Open

# Movement Increments
BASE_STEP = 10.0  # Degrees per button click
ARM_STEP = 10.0   # Degrees per button click

# Animation speed parameters
ANIMATION_STEP = 1.0  # Degrees per step to interpolate towards target
ANIMATION_DELAY = 15  # Milliseconds between animation frames

# Drawing dimensions
CANVAS_WIDTH = 480
CANVAS_HEIGHT = 500

# Arm segment lengths for drawing (in pixels)
ARM_LENGTH = 160
GRIPPER_FINGER_LENGTH = 25
GRIPPER_SPAN_OPEN = 20
GRIPPER_SPAN_CLOSED = 8
