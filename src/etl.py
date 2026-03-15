import pandas as pd
import numpy as np
from pathlib import Path

from sqlalchemy import text
from src.config import ENGINE


BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

def create_schema(schema_name="analytics"):
    with ENGINE.begin() as conn:
        conn.execute(
            text(f"CREATE SCHEMA IF NOT EXISTS {schema_name};")
        )


def load_to_postgres(df, table_name, schema="analytics"):
    df.to_sql(
        table_name,
        ENGINE,
        schema=schema,
        if_exists="replace",
        index=False
    )


def run_etl():
    # ===== EXTRACT =====
    df_cards = pd.read_csv(RAW_DIR / "cards_data.csv")
    df_transactions = pd.read_csv(RAW_DIR / "transactions_data.csv")
    df_users = pd.read_csv(RAW_DIR / "users_data.csv")

    df_labels = pd.read_json(RAW_DIR/"train_fraud_labels.json")
    df_labels = df_labels.reset_index()
    df_labels.columns = ['transaction_id', 'target']
    
    df_mcc = pd.read_json(RAW_DIR/"mcc_codes.json",typ='series').reset_index()
    df_mcc.columns = ['mcc_code', 'mcc_description']

    # ===== TRANSFORM =====
    # ===== CARDS =====
    df_cards = df_cards.rename(columns={'id': 'card_id'})

    df_cards["credit_limit"] = (
        df_cards["credit_limit"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    df_cards["credit_limit"] = pd.to_numeric(
        df_cards["credit_limit"], errors="coerce"
    )

    # ===== TRANSACTIONS =====
    df_transactions = df_transactions.rename(columns={'id': 'transaction_id'})

    df_transactions["amount"] = (
        df_transactions["amount"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    df_transactions["amount"] = pd.to_numeric(
        df_transactions["amount"], errors="coerce"
    )
    df_transactions.replace('',np.nan,inplace=True)

    # ===== USERS =====
    df_users = df_users.rename(columns={'id': 'client_id'})

    for col in ["per_capita_income", "yearly_income", "total_debt"]:
        df_users[col] = (
            df_users[col]
            .astype(str)
            .str.replace("$", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.strip()
        )

        df_users[col] = pd.to_numeric(
            df_users[col], errors="coerce"
        )
    

    # ===== SAVE =====
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    df_cards.to_csv(PROCESSED_DIR / "cards_clean.csv", index=False)
    df_users.to_csv(PROCESSED_DIR / "users_clean.csv", index=False)
    df_transactions.to_csv(PROCESSED_DIR / "transactions_clean.csv", index=False)
    df_labels.to_csv(PROCESSED_DIR/"labels.csv", index=False)
    df_mcc.to_csv(PROCESSED_DIR/"mcc_codes.csv", index=False)

    # ===== LOAD TO DATABASE =====
        # ===== 4. LOAD TO DATABASE (ANALYTICS) =====
    create_schema("analytics")

    load_to_postgres(df_cards, "cards")
    load_to_postgres(df_users, "users")
    load_to_postgres(df_transactions, "transactions")
    load_to_postgres(df_labels, "labels")
    load_to_postgres(df_mcc, "mcc_codes")
    return df_cards, df_users, df_transactions, df_labels, df_mcc




