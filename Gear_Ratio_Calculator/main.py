"""
main.py
-------
The application entry point. It launches the Tkinter graphical interface
by assembling components using constants, validation, calculations, and utility styles.
"""

import tkinter as tk
from tkinter import messagebox

# Local imports from modular files
from constants import (
    COLOR_PRIMARY,
    COLOR_SECONDARY,
    COLOR_BACKGROUND,
    COLOR_CARD_BG,
    COLOR_BORDER,
    COLOR_TEXT_MAIN,
    COLOR_TEXT_MUTED,
    COLOR_ACCENT_GREEN,
    FONT_FAMILY,
    ENGINEERING_REFERENCE_TEXTS
)
from calculations import (
    calculate_gear_ratio,
    calculate_output_rpm,
    determine_system_behavior
)
from validation import validate_inputs
from utils import draw_vector_gear

class GearCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gear Ratio & Motor Speed Calculator")
        self.root.geometry("900x650")
        self.root.minsize(850, 600)
        self.root.configure(bg=COLOR_BACKGROUND)

        # Build UI layout components
        self.create_header()
        self.create_main_content()
        self.reset_results() # Set initial default results display

    def create_header(self):
        """Creates the prominent Navy Blue header containing title and vector gear graphic."""
        header_frame = tk.Frame(self.root, bg=COLOR_PRIMARY, height=80)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        # Canvas for the dynamically drawn vector gear icon
        self.gear_canvas = tk.Canvas(header_frame, width=60, height=60, bg=COLOR_PRIMARY, highlightthickness=0)
        self.gear_canvas.pack(side="left", padx=(25, 10), pady=10)
        
        # Call drawing utility
        draw_vector_gear(
            self.gear_canvas, 
            xc=30, yc=30, 
            r_outer=16, r_inner=9, r_shaft=4, 
            num_teeth=8, 
            primary_color=COLOR_PRIMARY
        )

        # Title Text Frame
        title_frame = tk.Frame(header_frame, bg=COLOR_PRIMARY)
        title_frame.pack(side="left", fill="y", pady=12)

        main_title = tk.Label(
            title_frame, 
            text="GEAR RATIO & MOTOR SPEED CALCULATOR", 
            font=(FONT_FAMILY, 15, "bold"), 
            fg="#FFFFFF", 
            bg=COLOR_PRIMARY
        )
        main_title.pack(anchor="w")

        subtitle = tk.Label(
            title_frame, 
            text="Mechanical Engineering Portfolio Project", 
            font=(FONT_FAMILY, 9, "italic"), 
            fg="#BACCDF", 
            bg=COLOR_PRIMARY
        )
        subtitle.pack(anchor="w")

    def create_main_content(self):
        """Creates the two-column responsive content area."""
        container = tk.Frame(self.root, bg=COLOR_BACKGROUND)
        container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Configure layout grids (50% left, 50% right)
        container.columnconfigure(0, weight=1, uniform="group1")
        container.columnconfigure(1, weight=1, uniform="group1")
        container.rowconfigure(0, weight=1)

        # --- LEFT COLUMN: INPUT CARD ---
        left_col = tk.Frame(container, bg=COLOR_BACKGROUND)
        left_col.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        # Input panel frame mimicking a card layout
        input_card = tk.Frame(left_col, bg=COLOR_CARD_BG, highlightbackground=COLOR_BORDER, highlightthickness=1)
        input_card.pack(fill="both", expand=True, ipady=15)
        
        card_title = tk.Label(
            input_card, 
            text="Calculator Inputs", 
            font=(FONT_FAMILY, 13, "bold"), 
            fg=COLOR_PRIMARY, 
            bg=COLOR_CARD_BG
        )
        card_title.pack(anchor="w", padx=20, pady=(15, 10))

        # Divider line
        divider = tk.Frame(input_card, height=1, bg=COLOR_BACKGROUND)
        divider.pack(fill="x", padx=20, pady=(0, 20))

        # Input fields container (allows proper vertical layout spacing)
        fields_frame = tk.Frame(input_card, bg=COLOR_CARD_BG)
        fields_frame.pack(fill="x", padx=20)

        # 1. Driver Gear Teeth
        lbl_driver = tk.Label(fields_frame, text="Driver Gear Teeth (N₁):", font=(FONT_FAMILY, 10, "bold"), fg=COLOR_TEXT_MAIN, bg=COLOR_CARD_BG)
        lbl_driver.pack(anchor="w", pady=(0, 4))
        self.ent_driver = tk.Entry(
            fields_frame, 
            font=(FONT_FAMILY, 11), 
            relief="flat", 
            bg="#F9FAFB", 
            highlightthickness=1, 
            highlightbackground=COLOR_BORDER, 
            highlightcolor=COLOR_SECONDARY
        )
        self.ent_driver.pack(fill="x", ipady=8, pady=(0, 15))
        
        # Tooltip hint for Driver
        hint_driver = tk.Label(fields_frame, text="Active gear connected directly to the motor.", font=(FONT_FAMILY, 8, "italic"), fg=COLOR_TEXT_MUTED, bg=COLOR_CARD_BG)
        hint_driver.pack(anchor="w", pady=(0, 15))

        # 2. Driven Gear Teeth
        lbl_driven = tk.Label(fields_frame, text="Driven Gear Teeth (N₂):", font=(FONT_FAMILY, 10, "bold"), fg=COLOR_TEXT_MAIN, bg=COLOR_CARD_BG)
        lbl_driven.pack(anchor="w", pady=(0, 4))
        self.ent_driven = tk.Entry(
            fields_frame, 
            font=(FONT_FAMILY, 11), 
            relief="flat", 
            bg="#F9FAFB", 
            highlightthickness=1, 
            highlightbackground=COLOR_BORDER, 
            highlightcolor=COLOR_SECONDARY
        )
        self.ent_driven.pack(fill="x", ipady=8, pady=(0, 15))
        
        # Tooltip hint for Driven
        hint_driven = tk.Label(fields_frame, text="Output gear driven by the driver gear.", font=(FONT_FAMILY, 8, "italic"), fg=COLOR_TEXT_MUTED, bg=COLOR_CARD_BG)
        hint_driven.pack(anchor="w", pady=(0, 15))

        # 3. Motor Speed (RPM)
        lbl_rpm = tk.Label(fields_frame, text="Motor Input Speed (RPM):", font=(FONT_FAMILY, 10, "bold"), fg=COLOR_TEXT_MAIN, bg=COLOR_CARD_BG)
        lbl_rpm.pack(anchor="w", pady=(0, 4))
        self.ent_rpm = tk.Entry(
            fields_frame, 
            font=(FONT_FAMILY, 11), 
            relief="flat", 
            bg="#F9FAFB", 
            highlightthickness=1, 
            highlightbackground=COLOR_BORDER, 
            highlightcolor=COLOR_SECONDARY
        )
        self.ent_rpm.pack(fill="x", ipady=8, pady=(0, 5))
        
        # Tooltip hint for RPM
        hint_rpm = tk.Label(fields_frame, text="Rotational speed of the driving motor.", font=(FONT_FAMILY, 8, "italic"), fg=COLOR_TEXT_MUTED, bg=COLOR_CARD_BG)
        hint_rpm.pack(anchor="w", pady=(0, 25))

        # Buttons Frame
        btn_frame = tk.Frame(input_card, bg=COLOR_CARD_BG)
        btn_frame.pack(fill="x", padx=20, pady=(10, 0))
        btn_frame.columnconfigure(0, weight=3)
        btn_frame.columnconfigure(1, weight=1)

        # Calculate Button
        btn_calculate = tk.Button(
            btn_frame, 
            text="Calculate Results", 
            font=(FONT_FAMILY, 11, "bold"), 
            bg=COLOR_PRIMARY, 
            fg="#FFFFFF", 
            relief="flat", 
            activebackground=COLOR_SECONDARY, 
            activeforeground="#FFFFFF", 
            cursor="hand2", 
            command=self.on_calculate
        )
        btn_calculate.grid(row=0, column=0, sticky="ew", padx=(0, 10), ipady=8)

        # Reset Button
        btn_reset = tk.Button(
            btn_frame, 
            text="Reset", 
            font=(FONT_FAMILY, 11, "bold"), 
            bg="#E5E7EB", 
            fg=COLOR_TEXT_MAIN, 
            relief="flat", 
            activebackground="#D1D5DB", 
            activeforeground=COLOR_TEXT_MAIN, 
            cursor="hand2", 
            command=self.on_reset
        )
        btn_reset.grid(row=0, column=1, sticky="ew", ipady=8)


        # --- RIGHT COLUMN: RESULTS & REFERENCE CARDS ---
        right_col = tk.Frame(container, bg=COLOR_BACKGROUND)
        right_col.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        # 1. RESULTS CARD (Top of Right Column)
        self.results_card = tk.Frame(right_col, bg=COLOR_CARD_BG, highlightbackground=COLOR_BORDER, highlightthickness=1)
        self.results_card.pack(fill="x", pady=(0, 15), ipady=10)

        results_title = tk.Label(
            self.results_card, 
            text="Calculation Results", 
            font=(FONT_FAMILY, 12, "bold"), 
            fg=COLOR_PRIMARY, 
            bg=COLOR_CARD_BG
        )
        results_title.pack(anchor="w", padx=20, pady=(15, 10))

        results_divider = tk.Frame(self.results_card, height=1, bg=COLOR_BACKGROUND)
        results_divider.pack(fill="x", padx=20, pady=(0, 15))

        # Values Row
        val_frame = tk.Frame(self.results_card, bg=COLOR_CARD_BG)
        val_frame.pack(fill="x", padx=20, pady=(0, 10))
        val_frame.columnconfigure(0, weight=1)
        val_frame.columnconfigure(1, weight=1)

        # Gear Ratio Card Display
        ratio_box = tk.Frame(val_frame, bg="#F9FAFB", highlightbackground="#E5E7EB", highlightthickness=1, bd=0)
        ratio_box.grid(row=0, column=0, sticky="nsew", padx=(0, 10), ipady=8)
        
        lbl_res_ratio_title = tk.Label(ratio_box, text="GEAR RATIO", font=(FONT_FAMILY, 8, "bold"), fg=COLOR_TEXT_MUTED, bg="#F9FAFB")
        lbl_res_ratio_title.pack(pady=(8, 2))
        self.lbl_res_ratio = tk.Label(ratio_box, text="--", font=(FONT_FAMILY, 16, "bold"), fg=COLOR_PRIMARY, bg="#F9FAFB")
        self.lbl_res_ratio.pack(pady=(0, 8))

        # Output Speed Card Display
        speed_box = tk.Frame(val_frame, bg="#F9FAFB", highlightbackground="#E5E7EB", highlightthickness=1, bd=0)
        speed_box.grid(row=0, column=1, sticky="nsew", padx=(10, 0), ipady=8)
        
        lbl_res_speed_title = tk.Label(speed_box, text="OUTPUT SPEED", font=(FONT_FAMILY, 8, "bold"), fg=COLOR_TEXT_MUTED, bg="#F9FAFB")
        lbl_res_speed_title.pack(pady=(8, 2))
        self.lbl_res_speed = tk.Label(speed_box, text="--", font=(FONT_FAMILY, 16, "bold"), fg=COLOR_PRIMARY, bg="#F9FAFB")
        self.lbl_res_speed.pack(pady=(0, 8))

        # Behavior Bar (Status Indicator)
        behavior_label_title = tk.Label(
            self.results_card, 
            text="SYSTEM BEHAVIOR:", 
            font=(FONT_FAMILY, 8, "bold"), 
            fg=COLOR_TEXT_MUTED, 
            bg=COLOR_CARD_BG
        )
        behavior_label_title.pack(anchor="w", padx=20, pady=(10, 2))

        self.behavior_bar = tk.Frame(self.results_card, bg="#F3F4F6", height=40)
        self.behavior_bar.pack(fill="x", padx=20, pady=(0, 15))
        self.behavior_bar.pack_propagate(False)

        self.lbl_behavior = tk.Label(
            self.behavior_bar, 
            text="Awaiting calculation inputs...", 
            font=(FONT_FAMILY, 10, "bold"), 
            fg=COLOR_TEXT_MUTED, 
            bg="#F3F4F6"
        )
        self.lbl_behavior.pack(expand=True)


        # 2. ENGINEERING REFERENCE CARD (Bottom of Right Column)
        ref_card = tk.Frame(right_col, bg=COLOR_CARD_BG, highlightbackground=COLOR_BORDER, highlightthickness=1)
        ref_card.pack(fill="both", expand=True, ipady=15)

        ref_title = tk.Label(
            ref_card, 
            text="Engineering Reference", 
            font=(FONT_FAMILY, 12, "bold"), 
            fg=COLOR_PRIMARY, 
            bg=COLOR_CARD_BG
        )
        ref_title.pack(anchor="w", padx=20, pady=(15, 10))

        ref_divider = tk.Frame(ref_card, height=1, bg=COLOR_BACKGROUND)
        ref_divider.pack(fill="x", padx=20, pady=(0, 15))

        # Reference Scrollable/Static Text
        ref_content = tk.Text(
            ref_card, 
            font=(FONT_FAMILY, 9), 
            wrap="word", 
            bg=COLOR_CARD_BG, 
            fg=COLOR_TEXT_MAIN, 
            bd=0, 
            highlightthickness=0
        )
        ref_content.pack(fill="both", expand=True, padx=20)
        
        # Populate reference content from constants
        self.insert_reference_text(ref_content)
        ref_content.config(state="disabled") # Make read-only

    def insert_reference_text(self, text_widget):
        """Inserts professional mechanical engineering explanations into the widget."""
        bullet = "• "
        
        text_widget.insert("end", "What is a Gear Ratio?\n", "heading")
        text_widget.insert("end", ENGINEERING_REFERENCE_TEXTS["what_is_gear_ratio"] + "\n\n", "body")

        text_widget.insert("end", "Where is it Used?\n", "heading")
        for app in ENGINEERING_REFERENCE_TEXTS["where_is_it_used"]:
            text_widget.insert("end", f"{bullet}{app}\n", "bullet")
        text_widget.insert("end", "\n")

        text_widget.insert("end", "Why is it Important?\n", "heading")
        text_widget.insert("end", ENGINEERING_REFERENCE_TEXTS["why_is_it_important"], "body")

        # Style tags
        text_widget.tag_configure("heading", font=(FONT_FAMILY, 10, "bold"), spacing1=5, spacing3=2, foreground=COLOR_PRIMARY)
        text_widget.tag_configure("body", font=(FONT_FAMILY, 9), spacing3=10, lmargin1=0)
        text_widget.tag_configure("bullet", font=(FONT_FAMILY, 9), spacing3=4, lmargin1=15, lmargin2=25)

    # ==========================================
    # EVENT HANDLERS & ACTIONS
    # ==========================================

    def on_calculate(self):
        """Validates inputs, runs formulas, and displays results with styled outcomes."""
        driver_text = self.ent_driver.get()
        driven_text = self.ent_driven.get()
        rpm_text = self.ent_rpm.get()

        try:
            # 1. Validate inputs
            driver_teeth, driven_teeth, motor_rpm = validate_inputs(driver_text, driven_text, rpm_text)

            # 2. Perform engineering calculations
            ratio = calculate_gear_ratio(driver_teeth, driven_teeth)
            out_rpm = calculate_output_rpm(motor_rpm, ratio)
            behavior = determine_system_behavior(ratio)

            # 3. Update Results Cards
            self.lbl_res_ratio.config(text=f"{ratio:.2f}:1")
            self.lbl_res_speed.config(text=f"{out_rpm:.2f} RPM")
            self.lbl_behavior.config(text=behavior.upper())

            # 4. Color code behavior indicator based on engineering impact
            if ratio > 1.0:
                self.behavior_bar.config(bg="#EFF6FF")  # Soft blue
                self.lbl_behavior.config(fg="#1D4ED8", bg="#EFF6FF") # Blue text
            elif ratio < 1.0:
                self.behavior_bar.config(bg="#FEF3C7")  # Soft amber/orange
                self.lbl_behavior.config(fg="#D97706", bg="#FEF3C7") # Orange text
            else:
                self.behavior_bar.config(bg="#ECFDF5")  # Soft emerald green
                self.lbl_behavior.config(fg=COLOR_ACCENT_GREEN, bg="#ECFDF5") # Green text

        except ValueError as ex:
            # Show friendly mechanical engineering validation popups
            messagebox.showerror("Invalid Engineering Data", str(ex))

    def on_reset(self):
        """Clears user entries and returns result cards to their initial states."""
        self.ent_driver.delete(0, tk.END)
        self.ent_driven.delete(0, tk.END)
        self.ent_rpm.delete(0, tk.END)
        self.reset_results()

    def reset_results(self):
        """Resets results labels to default placeholders."""
        self.lbl_res_ratio.config(text="--")
        self.lbl_res_speed.config(text="--")
        self.lbl_behavior.config(text="AWAITING CALCULATION INPUTS...", fg=COLOR_TEXT_MUTED, bg="#F3F4F6")
        self.behavior_bar.config(bg="#F3F4F6")

if __name__ == "__main__":
    app_root = tk.Tk()
    app = GearCalculatorApp(app_root)
    app_root.mainloop()
