import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import kstest, norm
import sys

def validate(input_file='synthetic_clinical_data.csv'):
    """
    Validate synthetic data quality through statistical tests and visualizations.
    
    Args:
        input_file (str): CSV file to validate
    
    Returns:
        dict: Validation results including p-value and test statistics
    """
    # Load Data
    try:
        df_synthetic = pd.read_csv(input_file) 
    except FileNotFoundError:
        print(f"Error: '{input_file}' not found. Please run synthetic_data_generator.py first.")
        return None
    
    # 1. Correlation Heatmap
    plt.figure(figsize=(6, 5))
    corr_matrix = df_synthetic[['Age', 'Tumor_Size_cm', 'Biomarker_A']].corr()
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title(f'Correlation Matrix ({input_file})')
    plt.savefig('correlation_heatmap.png')
    print("Saved correlation_heatmap.png")
    
    # 2. Histogram for Age Distribution
    plt.figure(figsize=(7, 5))
    sns.histplot(df_synthetic['Age'], kde=True, bins=20)
    plt.title(f'Distribution of Age ({input_file})')
    plt.savefig('age_distribution.png')
    print("Saved age_distribution.png")
    
    # 3. KS-Test for Age (Comparison with Theoretical Normal)
    # Theoretical target: Mean 60, Std Dev 10.

    # Normalize the data for the KS-test (required to compare against N(0,1))
    normalized_age = (df_synthetic['Age'] - 60) / 10
    ks_statistic, p_value = kstest(normalized_age, 'norm')
    
    print(f"\n--- KS-Test Results ---")
    print(f"Variable: Age")
    print(f"KS Statistic: {ks_statistic:.3f}")
    print(f"P-Value: {p_value:.3f}")
    
    # Alpha = 0.05
    if p_value > 0.05:
        print("Conclusion: The distribution of Age is NOT significantly different from the theoretical Normal distribution (p > 0.05). Data is valid.")
    else:
        print("Conclusion: The distribution of Age IS significantly different from the theoretical Normal distribution (p < 0.05). Review generation process.")
    
    # 4. Visual Comparison: Synthetic vs. Simulated 'Real' Data
    # This step validates the visual quality of synthetic data against a reference set.

    # Simulate 'Real' Data (In a real project, load the actual dataset here)
    np.random.seed(43) # Different seed for variation
    N_real = 800 
    # Simulate a slightly different distribution (Mean 61, Std Dev 9)
    df_real_age = np.clip(np.random.normal(loc=61, scale=9, size=N_real).astype(int), 25, 90)
    
    plt.figure(figsize=(8, 6))
    sns.histplot(df_synthetic['Age'], kde=True, bins=20, color='blue', alpha=0.5, label='Synthetic Data')
    sns.histplot(df_real_age, kde=True, bins=20, color='red', alpha=0.5, label='Simulated Real Data')
    
    plt.title('Age Distribution: Synthetic vs. Simulated Real')
    plt.xlabel('Age')
    plt.legend()
    plt.savefig('age_comparison.png')
    print("Saved age_comparison.png")
    
    return {
        'ks_statistic': ks_statistic,
        'p_value': p_value,
        'is_valid': p_value > 0.05
    }

if __name__ == "__main__":
    # Check if a file was provided as command-line argument
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = 'synthetic_clinical_data.csv'
    
    validate(input_file)