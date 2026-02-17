import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

def plot_log_analysis(csv_file):
    if not os.path.exists(csv_file):
        print(f"Error: {csv_file} not found.")
        return

    try:
        # Load and clean data
        df = pd.read_csv(csv_file)
        df.columns = df.columns.str.strip()
        for col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        df.dropna(inplace=True)

        # Calculate Relative Error (avoid division by zero if Standard is 0)
        # For standard log, log2(1.0) is 0.0. 
        df['Rel_Error'] = df.apply(
            lambda row: abs(row['Difference']) / abs(row['Log2_Std']) if abs(row['Log2_Std']) > 1e-9 else 0.0, 
            axis=1
        )

        # Setup Plot Style
        plt.style.use('bmh') # clean style

        # 1. Main Comparison (Log-Linear)
        plt.figure(figsize=(12, 6))
        plt.plot(df['Input'], df['Log2_Custom'], label='Custom Log2', linestyle='--', linewidth=2, alpha=0.8)
        plt.plot(df['Input'], df['Log2_Std'], label='Standard Log2', linewidth=2, alpha=0.5)
        plt.xlabel('Input Value')
        plt.ylabel('Log2 Output')
        plt.title('Log2 Function Comparison')
        plt.legend()
        plt.grid(True)
        plt.savefig('log2_comparison.png')
        print("Saved log2_comparison.png")

        # 2. Absolute Error
        plt.figure(figsize=(12, 6))
        plt.plot(df['Input'], df['Difference'], color='crimson')
        plt.xlabel('Input Value')
        plt.ylabel('Absolute Difference (Custom - Std)')
        plt.title('Absolute Error vs Input')
        plt.axhline(0, color='black', linewidth=0.5)
        plt.grid(True)
        plt.savefig('log2_abs_error.png')
        print("Saved log2_abs_error.png")

        # 3. Relative Error %
        plt.figure(figsize=(12, 6))
        plt.plot(df['Input'], df['Rel_Error'] * 100, color='darkorange') # Convert to percentage
        plt.xlabel('Input Value')
        plt.ylabel('Relative Error (%)')
        plt.title('Relative Error Percentage vs Input')
        plt.grid(True)
        plt.savefig('log2_rel_error.png')
        print("Saved log2_rel_error.png")

        # 4. Error Distribution
        plt.figure(figsize=(10, 6))
        plt.hist(df['Difference'], bins=50, color='teal', alpha=0.7, edgecolor='black')
        plt.xlabel('Error Magnitude')
        plt.ylabel('Frequency')
        plt.title('Distribution of Absolute Errors')
        plt.grid(True)
        plt.savefig('log2_error_dist.png')
        print("Saved log2_error_dist.png")

    except Exception as e:
        print(f"Analysis failed: {e}")

if __name__ == "__main__":
    plot_log_analysis("log2_study.csv")
