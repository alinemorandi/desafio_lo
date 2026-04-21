import pandas as pd
import os
import gdown
from datetime import datetime

DATA_DIR = "data"
RAW_DATA_PATH = os.path.join(DATA_DIR, "dados_transacoes.csv")
BRONZE_LAYER = os.path.join(DATA_DIR, "bronze_table.parquet")
SILVER_LAYER = os.path.join(DATA_DIR, "silver_table.parquet")

def run_silver_layer():
    """SILVER LAYER: Automated Cleaning and Data Quality."""
    print("\n[SILVER] Executin data cleanup and quality control.")
    df_bronze = pd.read_parquet(BRONZE_LAYER)
    total_in = len(df_bronze)

    # 1. Cleaning and datatype 
    df_bronze['timestamp'] = pd.to_datetime(df_bronze['timestamp'], errors='coerce')
    df_bronze['risk_score'] = pd.to_numeric(df_bronze['risk_score'], errors='coerce')
    df_bronze['amount'] = pd.to_numeric(df_bronze['amount'], errors='coerce')

    # 2. Error Identification
    # Considered an error: records with null vital fields or conversion failure.
    mask_erros = df_bronze[['timestamp', 'receiving_address', 'amount']].isnull().any(axis=1)
    df_erros = df_bronze[mask_erros]
    df_silver = df_bronze[~mask_erros].copy()

    # 3. Quality Metrics
    qtd_erros = len(df_erros)
    compliance = ((total_in - qtd_erros) / total_in) * 100

    print("-" * 40)
    print("QAULITY REPORT (DATA QUALITY):")
    print(f"Total records:: {total_in}")
    print(f"Number of errors: {qtd_erros}")
    print(f"Percentage of compliance:: {compliance:.2f}%")
    print("-" * 40)

    df_silver.to_parquet(SILVER_LAYER, index=False)
    return df_silver

if __name__ == "__main__":
    run_silver_layer()