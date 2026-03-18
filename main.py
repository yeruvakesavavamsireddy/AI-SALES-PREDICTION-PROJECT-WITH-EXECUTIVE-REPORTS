import os
import pandas as pd
from src.data_loader import load_sales_data
from src.data_cleaning import clean_data
from src.model_training import train_sales_model
from src.visualization import save_plots

# Configurations
DATA_PATH = "data/sales_data.csv"
OUTPUT_DIR = "outputs"
REPORT_DIR = "reports"
TARGET = "sales" # Ensure your CSV has a column named 'sales'

def run_pipeline():
    # 1. Load
    raw_data = load_sales_data(DATA_PATH)
    
    # 2. Clean
    processed_data = clean_data(raw_data)
    
    # 3. Train
    model, metrics, feature_names = train_sales_model(processed_data, TARGET)
    print(f"Model Performance: MAE: {metrics['MAE']:.2f}, R2: {metrics['R2']:.2f}")
    
    # 4. Predict (on entire set for export)
    X = processed_data.drop(columns=[TARGET])
    processed_data['predicted_sales'] = model.predict(X)
    
    # 5. Save Results
    processed_data.to_csv(f"{OUTPUT_DIR}/predictions.csv", index=False)
    save_plots(processed_data, TARGET, OUTPUT_DIR)
    
    # 6. Generate Executive Summary
    with open(f"{REPORT_DIR}/executive_summary.txt", "w") as f:
        f.write(f"AI Sales Prediction Report\n{'='*25}\n")
        f.write(f"Model Accuracy (R2): {metrics['R2']*100:.2f}%\n")
        f.write(f"Average Error (MAE): {metrics['MAE']:.2f}\n")
        f.write("\nTop Features: " + ", ".join(feature_names[:5]))

    print("Execution complete. Check 'outputs' and 'reports' folders.")

if __name__ == "__main__":
    run_pipeline()