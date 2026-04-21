import pandas as pd
import sqlite3
import os

# Config path
DATA_DIR = "data"
SILVER_LAYER = os.path.join(DATA_DIR, "silver_table.parquet")
DB_PATH = os.path.join(DATA_DIR, "desafio_dados.db")

def run_gold_layer():
    """
    GOLD LAYER: Transforms Silver's data and persists it in SQL tables..
    """
    print("\n[GOLD] Generating result-tables in the database...")
    
    if not os.path.exists(SILVER_LAYER):
        print(f"Error: fILE {SILVER_LAYER} NOT FOUND. Run the pipeline silver first.")
        return

    df_silver = pd.read_parquet(SILVER_LAYER)
    
    # Connection to the SQLite database
    conn = sqlite3.connect(DB_PATH)

    # "location_region" average "risk score" desc
    tabela_risco = (
        df_silver.groupby('location_region')['risk_score']
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )
    tabela_risco.to_sql('media_risco_regiao', conn, if_exists='replace', index=False)
    print("✓ Table 'media_risco_regiao' created.")

    # Top 3 "receiving address" highest "amount" (vendas recentes)
    # 1. Filter: transaction_type == 'sale'
    df_sales = df_silver[df_silver['transaction_type'] == 'sale'].copy()
    
    # 2. Most recent transaction ("timestamp") each "receiving address"
    df_recent = (
        df_sales.sort_values('timestamp', ascending=False)
        .drop_duplicates('receiving_address')
    )
    
    # 3. Top 3 highest "amount" between transactions
    tabela_top_vendas = (
        df_recent.nlargest(3, 'amount')
        [['receiving_address', 'amount', 'timestamp']] # [cite: 12]
    )
    
    tabela_top_vendas.to_sql('top_3_vendas_recentes', conn, if_exists='replace', index=False)
    print("✓ Table 'top_3_vendas_recentes' created.")
    
    conn.close()
    print(f"\nSucess! Database was generated in: {DB_PATH}")

if __name__ == "__main__":
    run_gold_layer()