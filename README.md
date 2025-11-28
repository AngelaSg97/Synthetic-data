# Synthetic Data Generator & Validator

This project generates synthetic clinical data and validates its statistical properties.

## Files
- `main.py`: **Interactive menu** - Primary entry point (recommended)
- `synthetic_data_generator.py`: Generates `synthetic_clinical_data.csv` (rule-based)
- `sdv_generator.py`: Generates `sdv_synthetic_data.csv` (AI-based)
- `synthetic_data_validator.py`: Validates the generated data and produces plots
- `Dockerfile`: Configuration for running the pipeline in a container

## Quick Start

### Recommended: Interactive Menu
Run the interactive menu to choose your generation method:
```bash
python main.py
```

The menu offers:
1. **Rule-Based Generator** - Fast, customizable
2. **AI-Based Generator (SDV)** - Realistic, learns from data
3. **Full Pipeline** - Generate seed + Amplify with AI + Validate
4. **Validate Existing Data** - Statistical tests and visualizations

---

## Advanced Usage

### Option 1: Local Python (Individual Scripts)
Ensure you have the dependencies installed:
```bash
pip install -r requirements.txt
```

Run the pipeline (Generator -> Validator):
```bash
python synthetic_data_generator.py && python synthetic_data_validator.py
```

### Option 2: Docker (Recommended for reproducibility)
Build the image:
```bash
docker build -t synthetic-data-app .
```

Run the full pipeline inside the container:
```bash
docker run --rm -v "$(pwd):/app" synthetic-data-app sh -c "python synthetic_data_generator.py && python synthetic_data_validator.py"
```
*Note: The `-v "$(pwd):/app"` flag mounts your current directory so the generated files are saved to your host machine.*

### Option 3: Advanced Generation (SDV - AI Powered)
To generate highly realistic data using Machine Learning (SDV):
```bash
python sdv_generator.py
```
This script:
1.  Learns from `synthetic_clinical_data.csv`.
2.  Generates new data in `sdv_synthetic_data.csv`.
3.  Prints a Quality Score (0-100%).
