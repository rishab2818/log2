# Log2 High-Performance Implementation

This repository contains a custom implementation of a Base-2 Logarithm (`Log2_RT`) for Ada, optimized for performance using bit-level manipulation and Minimax polynomial approximation.

It includes a comprehensive validation suite, error analysis, and a specialized study on its suitability for Flight Control Systems.

## 📂 Repository Structure

### **Source Code (Root)**
*   `log2_pkg.ads` / `.adb`: The core implementation of the Log2 algorithm.
*   `test.adb`: The test harness used to generate accuracy data and verify operational ranges.

### **Study & Analysis (`/study`)**
The `study/` directory contains all analysis reports, raw data, and visualization scripts.

*   **📄 [Comprehensive Analysis](study/Comprehensive_Analysis.md)**
    *   **What it is:** The main technical report.
    *   **Contents:** detailed mathematical derivation (Remez algorithm), computer science principles (IEEE 754 bit hacking), and error statistics across the full float range.
*   **✈️ [Flight Control Safety Analysis](study/Flight_Control_Analysis.md)**
    *   **What it is:** A specialized safety verification for control loops.
    *   **Contents:** Analysis of monotonicity, derivative smoothness (slope spikes), and specific "worse-case" input scenarios that could destabilize a PID controller.
*   **📊 Raw Data & Scripts**
    *   `log2_study.csv`: The raw input/output dataset covering $10^{-5}$ to $10^{38}$.
    *   `calculate_max_error.py`: Python script used to compute max error and check monotonicity.
    *   `plot_logs.py`: Python script used to generate the error plots.

## 🚀 Key Findings

| Metric | Result | Notes |
| :--- | :--- | :--- |
| **Operational Range** | $1.18 \times 10^{-38}$ to $3.40 \times 10^{38}$ | Works correctly for all **normalized positive** floats. |
| **Max Absolute Error** | $\approx 7.63 \times 10^{-6}$ | Very high accuracy for approximation. |
| **Max Relative Error** | $\approx 1.30 \times 10^{-7}$ | Stable across the entire range. |
| **Monotonicity** | **PASSED** | Strictly increasing function (required for stability). |
| **Smoothness** | **WARNING** | Derivative spike of $\sim 0.32$ at inputs near $\sqrt{2}$. |

### ⚠️ Limitations & Safety
1.  **Invalid Inputs:** The function fails silently (returns incorrect values) for:
    *   **Zero** ($0.0$)
    *   **Negative Numbers** ($< 0.0$)
    *   **Subnormal Numbers** ($< 1.18 \times 10^{-38}$)
    *   **Infinity / NaN**
2.  **Control Loop Usage:** Due to the derivative spike at the range reduction crossover, **filtering is recommended** if using this function in a high-bandwidth derivative (D-term) control loop.

## 🛠️ How to Run

### 1. Build and Run the Test
Generating the `log2_study.csv` dataset:
```bash
gnatmake test.adb
./test.exe
```

### 2. Run the Analysis
Reproducing the error statistics and safety checks:
```bash
cd study
python calculate_max_error.py
```

### 3. Generate Plots
Creating the visualization images:
```bash
cd study
python plot_logs.py
```
