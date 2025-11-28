# CODE/sdv_generator.py

import pandas as pd
from sdv.single_table import GaussianCopulaSynthesizer
from sdv.metadata import SingleTableMetadata
from sdv.evaluation.single_table import evaluate_quality

def generate(input_file='synthetic_clinical_data.csv', output_file='sdv_synthetic_data.csv', num_rows=1000):
    """
    Generate synthetic data using SDV (Synthetic Data Vault).
    
    Args:
        input_file (str): Input CSV file to learn from
        output_file (str): Output CSV filename
        num_rows (int): Number of rows to generate
    
    Returns:
        tuple: (synthetic_data, quality_score)
    """
    # 1. Load the "Real" Data (The Teacher)
    try:
        real_data = pd.read_csv(input_file)
        print(f"Loaded '{input_file}' successfully.")
    except FileNotFoundError:
        print(f"Error: '{input_file}' not found. Please run synthetic_data_generator.py first.")
        return None, None
    
    # 2. Detect Metadata
    metadata = SingleTableMetadata()
    metadata.detect_from_dataframe(data=real_data)
    
    # Explicitly set PatientID as the primary key
    if 'PatientID' in metadata.columns:
        metadata.update_column(column_name='PatientID', sdtype='id')
    
    print("\n--- Metadata Detected ---")
    print(metadata)
    
    # 3. Initialize and Train the Synthesizer
    synthesizer = GaussianCopulaSynthesizer(metadata)
    
    print("\nTraining the model... (this might take a moment)")
    synthesizer.fit(real_data)
    print("Model training complete.")
    
    # 4. Generate New Data
    print("\nGenerating new synthetic data...")
    synthetic_data = synthesizer.sample(num_rows=num_rows)
    
    # 5. Save the Data
    synthetic_data.to_csv(output_file, index=False)
    print(f"Saved new data to '{output_file}'.")
    
    # 6. Evaluate Quality
    print("\n--- Quality Evaluation ---")
    quality_report = evaluate_quality(real_data, synthetic_data, metadata)
    quality_score = quality_report.get_score() * 100
    
    print(f"\nOverall Quality Score: {quality_score:.2f}%")
    
    return synthetic_data, quality_score

if __name__ == "__main__":
    generate()
