# CODE/synthetic_data_generator.py

import pandas as pd
import numpy as np
from faker import Faker
import hashlib 

def generate(num_rows=1000, output_file='synthetic_clinical_data.csv'):
    """
    Generate synthetic clinical data using rule-based approach.
    
    Args:
        num_rows (int): Number of rows to generate
        output_file (str): Output CSV filename
    
    Returns:
        pd.DataFrame: Generated synthetic data
    """
    # Configuration (for reproducibility)
    np.random.seed(42)
    fake = Faker('en_US')
    
    # 1. Base Variables (uncorrelated)
    data = {}
    # Unique, anonymous IDs using SHA-256 hash
    data['PatientID'] = [hashlib.sha256(fake.uuid4().encode()).hexdigest()[:8] for _ in range(num_rows)]
    data['Gender'] = np.random.choice(['Female', 'Male'], size=num_rows, p=[0.6, 0.4])
    
    # 2. Variables with Normal Distribution
    # Age: Mean 60, Std Dev 10 (Clipped for realistic range)
    data['Age'] = np.clip(np.random.normal(loc=60, scale=10, size=num_rows).astype(int), 25, 90)
    
    # Tumor_Size_cm: Mean 4.5, Std Dev 1.5
    data['Tumor_Size_cm'] = np.clip(np.random.normal(loc=4.5, scale=1.5, size=num_rows), 1.0, 10.0).round(2)
    
    # 3. Correlated Variables (The key step)
    # Biomarker_A: Strong positive correlation with Tumor_Size_cm
    # Formula: Biomarker_A = 0.5 * Tumor_Size_cm + Noise
    noise = np.random.normal(loc=0, scale=0.5, size=num_rows)
    data['Biomarker_A'] = (0.5 * data['Tumor_Size_cm'] + noise).round(2)
    
    # 4. Categorical Variables
    # Diagnosis: 3 classes with probabilities 50/30/20
    data['Diagnosis'] = np.random.choice(['Type A', 'Type B', 'Type C'], size=num_rows, p=[0.5, 0.3, 0.2])
    
    # Create and save DataFrame
    df_synthetic = pd.DataFrame(data)
    df_synthetic.to_csv(output_file, index=False)
    print(f"Synthetic Data Generated and saved to '{output_file}'.")
    
    return df_synthetic

if __name__ == "__main__":
    generate()