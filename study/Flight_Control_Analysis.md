# Flight Control System (FCS) Criticality Study: Log2_RT

## 1. Objective
Determine if the `Log2_RT` algorithm is safe for use in safety-critical Flight Control Systems.
**Criticality Criteria:**
1.  **Monotonicity:** Function must be strictly increasing. Reversals cause positive feedback loops.
2.  **Smoothness:** First derivative (slope) must not have large discontinuities (spikes), which cause actuator kicks.
3.  **Accuracy:** Error magnitude must be within sensor noise floors.

## 2. Methodology Setup
To conduct this study, we performed a high-density sweep:
- **Range:** `10^-5` to `3.4e38`
- **Metrics Computed:**
    - Absolute Error vs Standard
    - Relative Error vs Standard
    - Monotonicity: $\Delta y / \Delta x > 0$
    - Smoothness: $\Delta^2 y$ (Change in slope)

## 3. Findings

### 3.1 Worst-Case Error
- **Max Absolute Error:** `7.63e-6` at input `~5.93e20`.
- **Max Relative Error:** `1.30e-7` at input `~0.85`.
    - **Impact:** Negligible. This is well below standard sensor noise (e.g., ADCs are typically 12-16 bit, resolution ~1e-4).

### 3.2 Monotonicity
- **Result:** **PASSED**.
- **Observation:** The function is strictly increasing across the tested range. No gain reversals were detected.

### 3.3 Smoothness (The "Worse" Case)
- **Max Slope Change:** `0.3219`.
- **Analysis:** This is a **SIGNIFICANT SPIKE**.
    - **Cause:** The `Log2_RT` algorithm uses a range reduction technique (swapping variables when $M > \sqrt{2}$). At the crossover point ($\approx 1.414$), the polynomial approximation switches, potentially causing a discontinuity in the first derivative.
    - **FCS Impact:** A derivative spike of 0.32 can be interpreted by a D-term (Derivative) in a PID controller as a sudden sophisticated command, potentially causing a "kick" or "glitch" in control surfaces.

## 4. Conclusion & Recommendations
**Status:** **CONDITIONALLY UNSAFE** due to Derivative Spikes.

**Why it is "Worse":**
While the *value* error is low, the *rate of change* error (slope discontinuity) is high. Standard library functions typically smooth these transitions better.

**Recommendation:**
1.  **Avoid in D-terms:** Do not use this function in the derivative path of a PID loop.
2.  **Filter:** Apply a low-pass filter to the output if used in a high-bandwidth loop.
3.  **Strict Range Check:** Wrap the function to return a safe fallback or error code for $X \le 0.0$.
