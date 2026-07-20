# gui.py
# Graphical User Interface for the Robotic Arm Control Simulator using Tkinter

import tkinter as tk
from tkinter import messagebox
from constants import *
from utils import polar_to_cartesian, get_top_down_projection, get_gripper_geometry, format_angle
from robot_arm import RobotArm

class RoboticArmGUI:
    def __init__(self, root):
        self.root = root
        self.root.title(WINDOW_TITLE)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.configure(bg=COLOR_BG_LIGHT)
        self.root.resizable(False, False)

        # Initialize the robotic arm simulator core
        self.robot = RobotArm()

        # Create GUI layout components
        self.create_header()
        self.create_main_layout()
        self.create_footer()

        # Bind keyboard shortcuts for convenient control
        self.bind_keyboard()

        # Start the animation and telemetry refresh loop
        self.animation_loop()

    def create_header(self):
        """Create the top engineering-themed header panel."""
        header_frame = tk.Frame(self.root, bg=COLOR_NAVY_DARK, height=70, bd=0)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        header_frame.pack_propagate(False)

        # Title Label
        title_label = tk.Label(
            header_frame, 
            text="ROBOTIC ARM CONTROL SIMULATOR", 
            font=("Segoe UI", 16, "bold"), 
            fg=COLOR_TEXT_LIGHT, 
            bg=COLOR_NAVY_DARK,
            anchor="w"
        )
        title_label.pack(side=tk.LEFT, padx=25, pady=(12, 2))

        # Subtitle / Department tag
        subtitle_label = tk.Label(
            header_frame, 
            text="Mechatronics & Robotics Portfolio | Academic Edition", 
            font=("Segoe UI", 9, "italic"), 
            fg=COLOR_STEEL_LIGHT, 
            bg=COLOR_NAVY_DARK,
            anchor="w"
        )
        subtitle_label.pack(side=tk.LEFT, padx=(0, 20), pady=(18, 0))

        # Version Badge
        version_label = tk.Label(
            header_frame,
            text="v1.0.0 (SIM)",
            font=("Consolas", 9, "bold"),
            fg=COLOR_ACCENT,
            bg=COLOR_NAVY_LIGHT,
            padx=8,
            pady=3,
            relief=tk.FLAT
        )
        version_label.pack(side=tk.RIGHT, padx=25, pady=20)

    def create_main_layout(self):
        """Create left side viewport canvas and right side control dashboard."""
        main_container = tk.Frame(self.root, bg=COLOR_BG_LIGHT)
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # =====================================================================
        # LEFT PANEL: VISUALIZATION CANVAS
        # =====================================================================
        canvas_container = tk.LabelFrame(
            main_container,
            text=" SIMULATION VIEWPORTS ",
            font=("Segoe UI Semibold", 10),
            fg=COLOR_NAVY_LIGHT,
            bg=COLOR_CARD_BG,
            bd=1,
            relief=tk.SOLID
        )
        canvas_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # The rendering Canvas with Grid lines
        self.canvas = tk.Canvas(
            canvas_container,
            width=CANVAS_WIDTH,
            height=CANVAS_HEIGHT,
            bg=COLOR_NAVY_DARK,
            bd=0,
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # =====================================================================
        # RIGHT PANEL: TELEMETRY & CONTROLS
        # =====================================================================
        right_panel = tk.Frame(main_container, bg=COLOR_BG_LIGHT, width=420)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH)

        # 1. Telemetry Dashboard Card
        self.create_telemetry_card(right_panel)

        # 2. Controllers Card
        self.create_controls_card(right_panel)

    def create_telemetry_card(self, parent):
        """Create the dashboard displaying real-time joint angles and warnings."""
        telemetry_card = tk.LabelFrame(
            parent,
            text=" SYSTEM TELEMETRY ",
            font=("Segoe UI Semibold", 10),
            fg=COLOR_NAVY_LIGHT,
            bg=COLOR_CARD_BG,
            bd=1,
            relief=tk.SOLID
        )
        telemetry_card.pack(fill=tk.X, pady=(0, 15))

        # Inner container for spacing
        inner_frame = tk.Frame(telemetry_card, bg=COLOR_CARD_BG, padx=15, pady=10)
        inner_frame.pack(fill=tk.X)

        # Grid config
        inner_frame.columnconfigure(0, weight=1)
        inner_frame.columnconfigure(1, weight=1)

        # Base Angle display
        lbl_base = tk.Label(inner_frame, text="Base Rotation (Joint 1)", font=("Segoe UI", 10), fg=COLOR_STEEL_DARK, bg=COLOR_CARD_BG, anchor="w")
        lbl_base.grid(row=0, column=0, sticky="ew", pady=5)
        self.val_base = tk.Label(inner_frame, text="+0.0°", font=("Consolas", 14, "bold"), fg=COLOR_NAVY_LIGHT, bg=COLOR_CARD_BG, anchor="e")
        self.val_base.grid(row=0, column=1, sticky="ew", pady=5)

        # Arm Angle display
        lbl_arm = tk.Label(inner_frame, text="Arm Elevation (Joint 2)", font=("Segoe UI", 10), fg=COLOR_STEEL_DARK, bg=COLOR_CARD_BG, anchor="w")
        lbl_arm.grid(row=1, column=0, sticky="ew", pady=5)
        self.val_arm = tk.Label(inner_frame, text="+45.0°", font=("Consolas", 14, "bold"), fg=COLOR_NAVY_LIGHT, bg=COLOR_CARD_BG, anchor="e")
        self.val_arm.grid(row=1, column=1, sticky="ew", pady=5)

        # Gripper Status display
        lbl_grip = tk.Label(inner_frame, text="End Effector (Gripper)", font=("Segoe UI", 10), fg=COLOR_STEEL_DARK, bg=COLOR_CARD_BG, anchor="w")
        lbl_grip.grid(row=2, column=0, sticky="ew", pady=5)
        self.val_grip = tk.Label(inner_frame, text="CLOSED", font=("Consolas", 12, "bold"), fg=COLOR_STEEL_LIGHT, bg=COLOR_CARD_BG, anchor="e")
        self.val_grip.grid(row=2, column=1, sticky="ew", pady=5)

        # Divider
        divider = tk.Frame(inner_frame, height=1, bg=COLOR_BORDER)
        divider.grid(row=3, column=0, columnspan=2, sticky="ew", pady=10)

        # System Status Message
        lbl_status_title = tk.Label(inner_frame, text="SIMULATION STATUS:", font=("Segoe UI Semibold", 9), fg=COLOR_STEEL_DARK, bg=COLOR_CARD_BG, anchor="w")
        lbl_status_title.grid(row=4, column=0, columnspan=2, sticky="w")
        
        self.lbl_status = tk.Label(
            inner_frame, 
            text="System Ready.", 
            font=("Segoe UI", 10), 
            fg=COLOR_NAVY_DARK, 
            bg=COLOR_CARD_BG, 
            anchor="w", 
            wraplength=370,
            justify=tk.LEFT
        )
        self.lbl_status.grid(row=5, column=0, columnspan=2, sticky="ew", pady=(2, 5))

        # Warning Notification Banner (hidden by default)
        self.warning_frame = tk.Frame(inner_frame, bg=COLOR_WARNING_BG, bd=1, relief=tk.SOLID, highlightbackground=COLOR_WARNING)
        self.warning_frame.grid(row=6, column=0, columnspan=2, sticky="ew", pady=(5, 5))
        
        self.lbl_warning = tk.Label(
            self.warning_frame,
            text="",
            font=("Segoe UI Semibold", 9),
            fg=COLOR_WARNING,
            bg=COLOR_WARNING_BG,
            anchor="w",
            padx=10,
            pady=6,
            wraplength=350,
            justify=tk.LEFT
        )
        self.lbl_warning.pack(fill=tk.X)
        self.warning_frame.grid_remove()  # Hide initially

    def create_controls_card(self, parent):
        """Create the Teach Pendant control interface with custom buttons."""
        controls_card = tk.LabelFrame(
            parent,
            text=" TEACH PENDANT INTERFACE ",
            font=("Segoe UI Semibold", 10),
            fg=COLOR_NAVY_LIGHT,
            bg=COLOR_CARD_BG,
            bd=1,
            relief=tk.SOLID
        )
        controls_card.pack(fill=tk.BOTH, expand=True)

        inner_frame = tk.Frame(controls_card, bg=COLOR_CARD_BG, padx=15, pady=10)
        inner_frame.pack(fill=tk.BOTH, expand=True)

        # Configure columns
        inner_frame.columnconfigure(0, weight=1)
        inner_frame.columnconfigure(1, weight=1)

        # ---------------------------------------------------------------------
        # SECTION 1: Joint 1 (Base)
        # ---------------------------------------------------------------------
        lbl_sec_base = tk.Label(inner_frame, text="BASE ROTATION (JOINT 1)", font=("Segoe UI", 9, "bold"), fg=COLOR_STEEL_DARK, bg=COLOR_CARD_BG, anchor="w")
        lbl_sec_base.grid(row=0, column=0, columnspan=2, sticky="w", pady=(5, 2))

        btn_base_l = self.make_styled_button(inner_frame, "◀ Rotate Base Left", lambda: self.robot.rotate_base(-1))
        btn_base_l.grid(row=1, column=0, sticky="ew", padx=(0, 5), pady=(0, 10))

        btn_base_r = self.make_styled_button(inner_frame, "Rotate Base Right ▶", lambda: self.robot.rotate_base(1))
        btn_base_r.grid(row=1, column=1, sticky="ew", padx=(5, 0), pady=(0, 10))

        # ---------------------------------------------------------------------
        # SECTION 2: Joint 2 (Arm)
        # ---------------------------------------------------------------------
        lbl_sec_arm = tk.Label(inner_frame, text="ARM ELEVATION (JOINT 2)", font=("Segoe UI", 9, "bold"), fg=COLOR_STEEL_DARK, bg=COLOR_CARD_BG, anchor="w")
        lbl_sec_arm.grid(row=2, column=0, columnspan=2, sticky="w", pady=(5, 2))

        btn_arm_dn = self.make_styled_button(inner_frame, "▼ Arm Down (Lower)", lambda: self.robot.rotate_arm(-1))
        btn_arm_dn.grid(row=3, column=0, sticky="ew", padx=(0, 5), pady=(0, 10))

        btn_arm_up = self.make_styled_button(inner_frame, "▲ Arm Up (Raise)", lambda: self.robot.rotate_arm(1))
        btn_arm_up.grid(row=3, column=1, sticky="ew", padx=(5, 0), pady=(0, 10))

        # ---------------------------------------------------------------------
        # SECTION 3: End Effector (Gripper)
        # ---------------------------------------------------------------------
        lbl_sec_grip = tk.Label(inner_frame, text="END EFFECTOR (GRIPPER)", font=("Segoe UI", 9, "bold"), fg=COLOR_STEEL_DARK, bg=COLOR_CARD_BG, anchor="w")
        lbl_sec_grip.grid(row=4, column=0, columnspan=2, sticky="w", pady=(5, 2))

        btn_grip_open = self.make_styled_button(inner_frame, "🗜 Open Gripper", lambda: self.robot.set_gripper(True))
        btn_grip_open.grid(row=5, column=0, sticky="ew", padx=(0, 5), pady=(0, 15))

        btn_grip_close = self.make_styled_button(inner_frame, "🔒 Close Gripper", lambda: self.robot.set_gripper(False))
        btn_grip_close.grid(row=5, column=1, sticky="ew", padx=(5, 0), pady=(0, 15))

        # Divider
        divider = tk.Frame(inner_frame, height=1, bg=COLOR_BORDER)
        divider.grid(row=6, column=0, columnspan=2, sticky="ew", pady=5)

        # ---------------------------------------------------------------------
        # SECTION 4: System Actions
        # ---------------------------------------------------------------------
        lbl_sec_sys = tk.Label(inner_frame, text="SYSTEM INITIALIZATION", font=("Segoe UI", 9, "bold"), fg=COLOR_STEEL_DARK, bg=COLOR_CARD_BG, anchor="w")
        lbl_sec_sys.grid(row=7, column=0, columnspan=2, sticky="w", pady=(5, 2))

        btn_home = self.make_styled_button(inner_frame, "🏠 Home Position", self.robot.go_home, color_theme="cyan")
        btn_home.grid(row=8, column=0, sticky="ew", padx=(0, 5), pady=(0, 5))

        btn_reset = self.make_styled_button(inner_frame, "🔄 Emergency Reset", self.robot.reset, color_theme="dark_gray")
        btn_reset.grid(row=8, column=1, sticky="ew", padx=(5, 0), pady=(0, 5))

        # Instruction info tag
        lbl_kbd = tk.Label(
            inner_frame, 
            text="Kbd shortcuts: ← / → (Base) | ↑ / ↓ (Arm) | Space (Gripper) | H (Home)", 
            font=("Segoe UI Italic", 8), 
            fg=COLOR_STEEL_LIGHT, 
            bg=COLOR_CARD_BG,
            justify=tk.CENTER
        )
        lbl_kbd.grid(row=9, column=0, columnspan=2, pady=(10, 0))

    def make_styled_button(self, parent, text, command, color_theme="navy"):
        """Create a custom-styled button with hover action feedback."""
        
        # Color profile setting
        if color_theme == "navy":
            bg_color = COLOR_NAVY_LIGHT
            fg_color = COLOR_TEXT_LIGHT
            hover_color = COLOR_ACCENT
        elif color_theme == "cyan":
            bg_color = COLOR_STEEL_DARK
            fg_color = COLOR_TEXT_LIGHT
            hover_color = COLOR_ACCENT
        else: # dark_gray
            bg_color = COLOR_STEEL_LIGHT
            fg_color = COLOR_TEXT_LIGHT
            hover_color = COLOR_WARNING

        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg_color,
            fg=fg_color,
            relief=tk.FLAT,
            bd=0,
            font=("Segoe UI Semibold", 10),
            padx=10,
            pady=8,
            activebackground=COLOR_STEEL_DARK,
            activeforeground=COLOR_TEXT_LIGHT,
            cursor="hand2"
        )

        def on_enter(event):
            btn.config(bg=hover_color)

        def on_leave(event):
            btn.config(bg=bg_color)

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

        return btn

    def create_footer(self):
        """Create a status bar at the very bottom."""
        footer = tk.Frame(self.root, bg=COLOR_BORDER, height=25)
        footer.pack(fill=tk.X, side=tk.BOTTOM)
        footer.pack_propagate(False)

        lbl_port = tk.Label(footer, text="PORT: Virtual Arm Sim", font=("Consolas", 8), fg=COLOR_STEEL_DARK, bg=COLOR_BORDER)
        lbl_port.pack(side=tk.LEFT, padx=15)

        lbl_rate = tk.Label(footer, text="SIM RATE: 60Hz", font=("Consolas", 8), fg=COLOR_STEEL_DARK, bg=COLOR_BORDER)
        lbl_rate.pack(side=tk.LEFT, padx=15)

        lbl_author = tk.Label(footer, text="Academic Portfolio Demonstration", font=("Segoe UI Semibold", 8), fg=COLOR_STEEL_DARK, bg=COLOR_BORDER)
        lbl_author.pack(side=tk.RIGHT, padx=15)

    def bind_keyboard(self):
        """Bind keyboard events to arm controls for extra user engagement."""
        self.root.bind("<Left>", lambda e: self.robot.rotate_base(-1))
        self.root.bind("<Right>", lambda e: self.robot.rotate_base(1))
        self.root.bind("<Up>", lambda e: self.robot.rotate_arm(1))
        self.root.bind("<Down>", lambda e: self.robot.rotate_arm(-1))
        self.root.bind("<space>", lambda e: self.robot.set_gripper(not self.robot.gripper_open))
        self.root.bind("<h>", lambda e: self.robot.go_home())
        self.root.bind("<H>", lambda e: self.robot.go_home())
        self.root.bind("<r>", lambda e: self.robot.reset())
        self.root.bind("<R>", lambda e: self.robot.reset())

    def update_telemetry(self):
        """Synchronize UI labels with internal RobotArm state variables."""
        self.val_base.config(text=format_angle(self.robot.current_base))
        self.val_arm.config(text=format_angle(self.robot.current_arm))
        
        # Style gripper badge
        if self.robot.gripper_open:
            self.val_grip.config(text="OPEN", fg=COLOR_ACCENT)
        else:
            self.val_grip.config(text="CLOSED", fg=COLOR_STEEL_LIGHT)

        # Update status message
        self.lbl_status.config(text=self.robot.info_msg, fg=COLOR_NAVY_DARK)

        # Handle Warning display
        if self.robot.warning_active:
            self.lbl_warning.config(text=self.robot.warning_msg)
            self.warning_frame.grid()
        else:
            self.warning_frame.grid_remove()

    def draw_simulation(self):
        """Render grid and geometric representations of the base and arm segments."""
        self.canvas.delete("all")
        
        # ---------------------------------------------------------------------
        # 1. DRAW GRID LINES (Engineering Grid theme)
        # ---------------------------------------------------------------------
        grid_spacing = 30
        for x in range(0, CANVAS_WIDTH, grid_spacing):
            self.canvas.create_line(x, 0, x, CANVAS_HEIGHT, fill="#132644", width=1)
        for y in range(0, CANVAS_HEIGHT, grid_spacing):
            if y != 250: # Exclude the main center divider
                self.canvas.create_line(0, y, CANVAS_WIDTH, y, fill="#132644", width=1)

        # Mid-point horizontal viewport divider line
        self.canvas.create_line(0, 250, CANVAS_WIDTH, 250, fill=COLOR_STEEL_DARK, width=2)

        # ---------------------------------------------------------------------
        # 2. TOP VIEWPORT: TOP-DOWN VIEW (X-Y Plane)
        # ---------------------------------------------------------------------
        self.canvas.create_text(15, 15, text="VIEWPORT A: TOP-DOWN (X-Y PLANAR PROJECTION)", fill=COLOR_STEEL_LIGHT, font=("Segoe UI Semibold", 8), anchor="w")
        
        top_cx, top_cy = CANVAS_WIDTH // 2, 125
        
        # Reference circular dial (protractor)
        self.canvas.create_oval(top_cx - 85, top_cy - 85, top_cx + 85, top_cy + 85, outline="#1E3F5F", width=1, dash=(3, 5))
        
        # Dial labels & radial lines at limits
        angles = [-90, -60, -30, 0, 30, 60, 90]
        for a in angles:
            x1, y1 = get_top_down_projection(top_cx, top_cy, 80, a)
            x2, y2 = get_top_down_projection(top_cx, top_cy, 85, a)
            self.canvas.create_line(x1, y1, x2, y2, fill=COLOR_STEEL_DARK, width=1)
            
            # Print degree texts
            xt, yt = get_top_down_projection(top_cx, top_cy, 98, a)
            self.canvas.create_text(xt, yt, text=f"{a}°", fill=COLOR_STEEL_LIGHT, font=("Segoe UI", 7))

        # Target direction indicator (dashed cyan vector)
        tx, ty = get_top_down_projection(top_cx, top_cy, 80, self.robot.target_base)
        self.canvas.create_line(top_cx, top_cy, tx, ty, fill=COLOR_ACCENT, width=1, dash=(3, 3))

        # Base turntable cylinder
        self.canvas.create_oval(top_cx - 28, top_cy - 28, top_cx + 28, top_cy + 28, fill=COLOR_STEEL_DARK, outline=COLOR_TEXT_LIGHT, width=1)

        # Arm projection line
        px, py = get_top_down_projection(top_cx, top_cy, 75, self.robot.current_base)
        self.canvas.create_line(top_cx, top_cy, px, py, fill=COLOR_TEXT_LIGHT, width=6, capstyle="round")
        # Center core line
        self.canvas.create_line(top_cx, top_cy, px, py, fill=COLOR_NAVY_DARK, width=2)

        # Projected Gripper crossbar
        # Perpendicular math
        import math
        rad = math.radians(self.robot.current_base)
        g_dx = math.sin(rad)
        g_dy = -math.cos(rad)
        g_px = math.cos(rad)
        g_py = math.sin(rad)
        
        # Draw small end effector crossbar in top view
        span = 14 if self.robot.gripper_open else 6
        gx1, gy1 = px - span * g_px, py - span * g_py
        gx2, gy2 = px + span * g_px, py + span * g_py
        self.canvas.create_line(gx1, gy1, gx2, gy2, fill=COLOR_ACCENT, width=3)

        # Visual indicator ring on base if limit is hit
        if self.robot.warning_active and abs(self.robot.target_base) >= BASE_MAX:
            self.canvas.create_oval(top_cx - 32, top_cy - 32, top_cx + 32, top_cy + 32, outline=COLOR_WARNING, width=2)

        # ---------------------------------------------------------------------
        # 3. BOTTOM VIEWPORT: SIDE ELEVATION (Y-Z Plane)
        # ---------------------------------------------------------------------
        self.canvas.create_text(15, 265, text="VIEWPORT B: SIDE ELEVATION (Y-Z LOCAL PLANE)", fill=COLOR_STEEL_LIGHT, font=("Segoe UI Semibold", 8), anchor="w")
        
        side_cx, side_cy = 160, 435
        
        # Reference elevation arch (0 to 90 degrees)
        self.canvas.create_arc(side_cx - 110, side_cy - 110, side_cx + 110, side_cy + 110, start=0, extent=90, style="arc", outline="#1E3F5F", width=1, dash=(3, 5))
        
        # Protractor markers
        side_angles = [0, 30, 45, 60, 90]
        for sa in side_angles:
            x1, y1 = polar_to_cartesian(side_cx, side_cy, 105, sa)
            x2, y2 = polar_to_cartesian(side_cx, side_cy, 110, sa)
            self.canvas.create_line(x1, y1, x2, y2, fill=COLOR_STEEL_DARK, width=1)
            
            # Print degree text
            xt, yt = polar_to_cartesian(side_cx, side_cy, 122, sa)
            self.canvas.create_text(xt, yt, text=f"{sa}°", fill=COLOR_STEEL_LIGHT, font=("Segoe UI", 7))

        # Horizontal ground floor line
        self.canvas.create_line(30, 480, CANVAS_WIDTH - 30, 480, fill=COLOR_STEEL_DARK, width=2)

        # Base support structure
        self.canvas.create_rectangle(side_cx - 20, side_cy, side_cx + 20, 480, fill=COLOR_STEEL_DARK, outline=COLOR_BORDER, width=1)

        # Target position guide-line (dashed cyan)
        tx_side, ty_side = polar_to_cartesian(side_cx, side_cy, ARM_LENGTH, self.robot.target_arm)
        self.canvas.create_line(side_cx, side_cy, tx_side, ty_side, fill=COLOR_ACCENT, width=1, dash=(3, 3))

        # Current Arm position link
        ax, ay = polar_to_cartesian(side_cx, side_cy, ARM_LENGTH, self.robot.current_arm)
        self.canvas.create_line(side_cx, side_cy, ax, ay, fill=COLOR_TEXT_LIGHT, width=12, capstyle="round")
        # Internal core detail to make the link look manufactured/realistic
        self.canvas.create_line(side_cx, side_cy, ax, ay, fill=COLOR_STEEL_LIGHT, width=6, capstyle="round")

        # Rotating Joint pivot pin
        self.canvas.create_oval(side_cx - 8, side_cy - 8, side_cx + 8, side_cy + 8, fill=COLOR_ACCENT, outline=COLOR_TEXT_LIGHT, width=1)

        # Gripper Assembly
        g_geom = get_gripper_geometry(
            ax, ay, self.robot.current_arm, 
            is_open=self.robot.gripper_open,
            finger_length=GRIPPER_FINGER_LENGTH,
            open_span=GRIPPER_SPAN_OPEN,
            closed_span=GRIPPER_SPAN_CLOSED
        )
        
        # Draw gripper crossbar
        cx1, cy1, cx2, cy2 = g_geom["crossbar"]
        self.canvas.create_line(cx1, cy1, cx2, cy2, fill=COLOR_TEXT_LIGHT, width=3)
        
        # Draw gripper claws
        lx1, ly1, lx2, ly2 = g_geom["left_finger"]
        rx1, ry1, rx2, ry2 = g_geom["right_finger"]
        self.canvas.create_line(lx1, ly1, lx2, ly2, fill=COLOR_ACCENT, width=3)
        self.canvas.create_line(rx1, ry1, rx2, ry2, fill=COLOR_ACCENT, width=3)

        # Wrist pivot pin
        self.canvas.create_oval(ax - 4, ay - 4, ax + 4, ay + 4, fill=COLOR_TEXT_LIGHT, outline=COLOR_NAVY_DARK, width=1)

        # Visual indicator ring on shoulder joint if arm limit is hit
        if self.robot.warning_active and (self.robot.target_arm <= ARM_MIN or self.robot.target_arm >= ARM_MAX):
            self.canvas.create_oval(side_cx - 15, side_cy - 15, side_cx + 15, side_cy + 15, outline=COLOR_WARNING, width=2)

    def animation_loop(self):
        """Continuous simulation step scheduler running at ~60 FPS."""
        # Update simulation coordinates
        self.robot.update_step()
        
        # Refresh drawing and data labels
        self.draw_simulation()
        self.update_telemetry()
        
        # Schedule the next frame
        self.root.after(ANIMATION_DELAY, self.animation_loop)
