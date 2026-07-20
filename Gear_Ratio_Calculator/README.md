# Gear Ratio & Motor Speed Calculator

A simple, professional desktop application designed as a portfolio project for Mechanical Engineering students. This tool assists in analyzing gear train behaviors, calculating gear ratios, and projecting output shaft speeds based on motor inputs.

---

## ⚙️ Mathematical Formulas

1. **Gear Ratio ($GR$):**
   $$GR = \frac{N_{\text{driven}}}{N_{\text{driver}}}$$
   Where $N$ represents the number of gear teeth.

2. **Output Speed ($N_{\text{out}}$ in RPM):**
   $$N_{\text{out}} = \frac{N_{\text{in}}}{GR} = N_{\text{in}} \times \left(\frac{N_{\text{driver}}}{N_{\text{driven}}}\right)$$
   Where $N_{\text{in}}$ is the input motor speed (RPM).

3. **System Behavior Classifications:**
   - **$GR > 1.0$**: **Speed Reduction (Torque Increases)**. Output gear rotates slower but multiplies input torque (mechanical advantage).
   - **$GR < 1.0$**: **Speed Increase (Torque Decreases)**. Output gear rotates faster but reduces available torque (overdrive).
   - **$GR = 1.0$**: **1:1 Ratio (Direct Drive)**. Speed and torque remain unchanged.

---

## 📂 File Structure

The project is structured modularly following software engineering separation of concerns:

```
Gear_Ratio_Calculator/
├── main.py              # Application entry point, GUI layout, and event handlers
├── calculations.py      # Core engineering mathematical logic
├── validation.py        # Input validator checking boundary conditions
├── constants.py         # Styling palette, layout configurations, and reference text
├── utils.py             # Vector canvas-drawing utility for the gear graphic
└── README.md            # Project overview and user documentation
```

---

## 🚀 How to Run the Program

No external installation packages are required. The project runs out of the box using Python's standard libraries.

1. Open a terminal (PowerShell, Command Prompt, or Bash).
2. Navigate to the project folder.
3. Run the following command:
   ```bash
   python main.py
   ```
