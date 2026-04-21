import pandas as pd
import os
import gdown
from datetime import datetime

# Path Config
FILE_ID = '16W67xlg8CNe_0jAM2L8ZeYYHpYhhQrMT'
DATA_DIR = "data"
RAW_DATA_PATH = os.path.join(DATA_DIR, "dados_transacoes.csv")
BRONZE_LAYER = os.path.join(DATA_DIR, "bronze_table.parquet")
SILVER_LAYER = os.path.join(DATA_DIR, "silver_table.parquet")

def download_raw_file():
    """LANDING ZONE: Download individual file."""
    print("Starting CSV download...")
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    
    # URL
    url = f'https://drive.google.com/uc?id={FILE_ID}'
    
    try:
        # Download the file to the specified path
        gdown.download(url, RAW_DATA_PATH, quiet=False)
        print(f"Download completed: {RAW_DATA_PATH}")
    except Exception as e:
        print(f"Download error: {e}")
        raise

def run_bronze_layer():
    """BRONZE LAYER: Raw ingestion with metadata."""
    print("\n[BRONZE] Reading CSV...")
    df_raw = pd.read_csv(RAW_DATA_PATH)
    
    # Add audit metadata
    df_raw['_extraction_timestamp'] = datetime.now()
    
    df_raw.to_parquet(BRONZE_LAYER, index=False)
    print(f"Bronze completed: {len(df_raw)} records.")

if __name__ == "__main__":
    download_raw_file()
    run_bronze_layer()