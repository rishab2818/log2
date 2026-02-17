import pandas as pd
import numpy as np

def analyze():
    try:
        df = pd.read_csv('log2_study.csv')
        df.columns = df.columns.str.strip()
        
        # Ensure correct types
        for col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        df.dropna(inplace=True)

        # Absolute Error
        # The 'Difference' column might be signed, so take abs()
        df['Abs_Diff'] = df['Difference'].abs()
        max_abs_error = df['Abs_Diff'].max()
        input_at_max_abs = df.loc[df['Abs_Diff'].idxmax()]['Input']

        # Relative Error
        # Avoid division by zero (Log2(1.0) = 0)
        # Using a small epsilon or filtering out zero
        df_nonzero = df[df['Log2_Std'].abs() > 1e-9].copy()
        df_nonzero['Rel_Error'] = df_nonzero['Abs_Diff'] / df_nonzero['Log2_Std'].abs()
        
        max_rel_error = df_nonzero['Rel_Error'].max()
        input_at_max_rel = df_nonzero.loc[df_nonzero['Rel_Error'].idxmax()]['Input']

        print(f"MAX ABSOLUTE ERROR: {max_abs_error:.10e} (at Input={input_at_max_abs})")
        print(f"MAX RELATIVE ERROR: {max_rel_error:.10e} (at Input={input_at_max_rel})")

        # --- Flight Control Safety Check ---
        print("\n--- FLIGHT CONTROL SAFETY METRICS ---")
        
        # 1. Monotonicity Check
        # Log function MUST be strictly increasing. If CustomLog(X+h) < CustomLog(X), 
        # it acts like negative feedback/gain reversal => DANGEROUS.
        # We check if diff between consecutive outputs is always > 0
        df['Slope'] = df['Log2_Custom'].diff()
        
        # Filter out the first NaN slope
        non_monotonic = df[ (df['Slope'] <= 0) & (df['Input'] > 1e-5) ]
        
        if not non_monotonic.empty:
            print(f"CRITICAL WARNING: FAILED MONOTONICITY CHECK!")
            print(f"Found {len(non_monotonic)} points where output did not increase despite input increasing.")
            print(non_monotonic[['Input', 'Log2_Custom', 'Slope']].head())
        else:
            print("PASSED: Monotonicity (Function is strictly increasing)")

        # 2. Smoothness / Derivative Jumps
        # Sudden changes in slope can cause 'bumps' in control actuators.
        # We calculate the 2nd derivative (change in slope).
        df['Slope_Change'] = df['Slope'].diff().abs()
        max_slope_change = df['Slope_Change'].max()
        print(f"Max Slope Change (Roughness): {max_slope_change:.5e}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    analyze()
