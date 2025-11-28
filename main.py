#!/usr/bin/env python3
"""
Synthetic Data Generator - Interactive Menu
Main entry point for generating synthetic clinical data.
"""

import sys
import synthetic_data_generator
import sdv_generator
import synthetic_data_validator

def print_banner():
    """Print welcome banner."""
    print("=" * 60)
    print("    SYNTHETIC DATA GENERATOR")
    print("=" * 60)
    print()

def print_menu():
    """Print main menu options."""
    print("Select a generation method:")
    print()
    print("  1. Rule-Based Generator")
    print("     → Fast, customizable, lightweight")
    print("     → Perfect for quick prototypes")
    print()
    print("  2. AI-Based Generator (SDV)")
    print("     → Learns from existing data")
    print("     → Maximum realism, complex patterns")
    print("     → Requires: synthetic_clinical_data.csv")
    print()
    print("  3. Full Pipeline")
    print("     → Generate seed data (Rule-Based)")
    print("     → Amplify with AI (SDV)")
    print("     → Validate results")
    print()
    print("  4. Validate Existing Data")
    print("     → Run statistical tests")
    print("     → Generate visualizations")
    print()
    print("  0. Exit")
    print()

def get_user_choice():
    """Get and validate user input."""
    while True:
        try:
            choice = input("Enter your choice (0-4): ").strip()
            if choice in ['0', '1', '2', '3', '4']:
                return choice
            else:
                print("❌ Invalid choice. Please enter 0, 1, 2, 3, or 4.")
        except KeyboardInterrupt:
            print("\n\nExiting...")
            sys.exit(0)

def option_1_rule_based():
    """Execute Rule-Based Generator."""
    print("\n" + "=" * 60)
    print("OPTION 1: Rule-Based Generator")
    print("=" * 60)
    print()
    
    try:
        num_rows = input("Number of rows to generate (default: 1000): ").strip()
        num_rows = int(num_rows) if num_rows else 1000
        
        print(f"\nGenerating {num_rows} rows...")
        synthetic_data_generator.generate(num_rows=num_rows)
        print("\n✅ Generation complete!")
        
    except ValueError:
        print("❌ Invalid number. Using default (1000).")
        synthetic_data_generator.generate()
    except Exception as e:
        print(f"❌ Error: {e}")

def option_2_ai_based():
    """Execute AI-Based Generator (SDV)."""
    print("\n" + "=" * 60)
    print("OPTION 2: AI-Based Generator (SDV)")
    print("=" * 60)
    print()
    
    try:
        num_rows = input("Number of rows to generate (default: 1000): ").strip()
        num_rows = int(num_rows) if num_rows else 1000
        
        print(f"\nGenerating {num_rows} rows using SDV...")
        data, score = sdv_generator.generate(num_rows=num_rows)
        
        if data is not None:
            print("\n✅ Generation complete!")
            print(f"   Quality Score: {score:.2f}%")
        else:
            print("\n❌ Generation failed. Make sure 'synthetic_clinical_data.csv' exists.")
            
    except ValueError:
        print("❌ Invalid number. Using default (1000).")
        sdv_generator.generate()
    except Exception as e:
        print(f"❌ Error: {e}")

def option_3_full_pipeline():
    """Execute Full Pipeline."""
    print("\n" + "=" * 60)
    print("OPTION 3: Full Pipeline")
    print("=" * 60)
    print()
    
    try:
        print("Step 1/3: Generating seed data (Rule-Based)...")
        synthetic_data_generator.generate(num_rows=1000)
        
        print("\nStep 2/3: Amplifying with AI (SDV)...")
        data, score = sdv_generator.generate(num_rows=1000)
        
        if data is not None:
            print(f"\n   Quality Score: {score:.2f}%")
            
            print("\nStep 3/3: Validating results...")
            results = synthetic_data_validator.validate()
            
            if results:
                print("\n✅ Full pipeline complete!")
                print(f"   Validation P-Value: {results['p_value']:.3f}")
                print(f"   Data Valid: {'Yes' if results['is_valid'] else 'No'}")
        else:
            print("\n❌ Pipeline failed at SDV step.")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def option_4_validate():
    """Execute Validator only."""
    print("\n" + "=" * 60)
    print("OPTION 4: Validate Existing Data")
    print("=" * 60)
    print()
    
    try:
        filename = input("CSV file to validate (default: synthetic_clinical_data.csv): ").strip()
        filename = filename if filename else 'synthetic_clinical_data.csv'
        
        print(f"\nValidating '{filename}'...")
        results = synthetic_data_validator.validate(input_file=filename)
        
        if results:
            print("\n✅ Validation complete!")
            print(f"   KS Statistic: {results['ks_statistic']:.3f}")
            print(f"   P-Value: {results['p_value']:.3f}")
            print(f"   Data Valid: {'Yes' if results['is_valid'] else 'No'}")
        else:
            print(f"\n❌ Validation failed. File '{filename}' not found.")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    """Main application loop."""
    print_banner()
    
    while True:
        print_menu()
        choice = get_user_choice()
        
        if choice == '0':
            print("\nGoodbye! 👋")
            sys.exit(0)
        elif choice == '1':
            option_1_rule_based()
        elif choice == '2':
            option_2_ai_based()
        elif choice == '3':
            option_3_full_pipeline()
        elif choice == '4':
            option_4_validate()
        
        print("\n" + "-" * 60 + "\n")
        input("Press Enter to continue...")
        print("\n" * 2)

if __name__ == "__main__":
    main()
