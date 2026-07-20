"""
constants.py
------------
Stores the GUI theme colors, styling fonts, and engineering reference texts
for the Gear Ratio & Motor Speed Calculator.
"""

# ==========================================
# THEME COLORS & FONTS
# ==========================================
COLOR_PRIMARY = "#1B365D"      # Navy Blue (Headers, primary accents)
COLOR_SECONDARY = "#2B4C7E"    # Steel Blue (Buttons, focus states)
COLOR_BACKGROUND = "#F0F2F5"   # Steel Gray (Application background)
COLOR_CARD_BG = "#FFFFFF"      # White (Cards / Containers)
COLOR_BORDER = "#D1D5DB"       # Light Gray (Card outlines)
COLOR_TEXT_MAIN = "#1F2937"    # Dark Charcoal (Primary text)
COLOR_TEXT_MUTED = "#6B7280"   # Slate Gray (Secondary/Muted text)
COLOR_ACCENT_RED = "#DC2626"   # Muted Red (Errors)
COLOR_ACCENT_GREEN = "#059669" # Forest Green (Success / 1:1 highlights)

FONT_FAMILY = "Segoe UI"

# ==========================================
# ENGINEERING REFERENCE TEXT
# ==========================================
ENGINEERING_REFERENCE_TEXTS = {
    "what_is_gear_ratio": (
        "A gear ratio represents the mathematical relationship between the rotational speeds of two or more interlocking gears. "
        "It is defined as the ratio of the number of teeth on the driven gear (output) to the number of teeth on the driver gear (input)."
    ),
    "where_is_it_used": [
        "Gearboxes: Used to adapt motor characteristics to load requirements.",
        "Automobiles: Multi-ratio transmissions maintain engine efficiency at various speeds.",
        "Robotics: High-ratio gear reducers generate precise, high-torque movements.",
        "Conveyors: Reduction gears match fast electric motors to slow conveyor belts."
    ],
    "why_is_it_important": (
        "Electric motors run most efficiently at relatively high speeds, but real-world mechanisms often require slow, powerful motions. "
        "Mechanical engineers leverage gear systems to adjust speed and multiply torque. "
        "According to the Law of Conservation of Energy, ignoring efficiency losses, a reduction in output speed results in a proportional "
        "increase in output torque (mechanical advantage)."
    )
}
