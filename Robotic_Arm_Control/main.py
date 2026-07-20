# main.py
# Application entry point for the Robotic Arm Control Simulator

import tkinter as tk
from gui import RoboticArmGUI

def main():
    # Initialize the main Tkinter window
    root = tk.Tk()
    
    # Instantiate the application GUI
    app = RoboticArmGUI(root)
    
    # Start the event loop
    root.mainloop()

if __name__ == "__main__":
    main()
