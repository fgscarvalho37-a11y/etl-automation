import requests
import pandas as pd
from datetime import datetime
import json
import os

# ── CONFIG ──
API_URL = "https://jsonplaceholder.typicode.com/posts"
OUTPUT_FILE = "output/posts.csv"
LOG_FILE = "output/etl_log.json"

def extract(url: str) -> list:
    """Extrai dados da API externa."""
    print(f"[EXTRACT] Consumindo API: {url}")
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    print(f"[EXTRACT] {len(data)} registros extraídos.")
    return data

def transform(data: list) -> pd.DataFrame:
    """Transforma e limpa os dados."""
    print("[TRANSFORM] Iniciando transformação...")
    df = pd.DataFrame(data)

    # Renomeia colunas
    df = df.rename(columns={
        "userId": "user_id",
        "id": "post_id",
        "title": "title",
        "body": "content"
    })

    # Limpa dados
    df["title"] = df["title"].str.strip().str.title()
    df["content"] = df["content"].str.replace("\n", " ").str.strip()
    df["word_count"] = df["content"].apply(lambda x: len(x.split()))
    df["extracted_at"] = datetime.now().isoformat()

    # Filtra posts com mais de 5 palavras
    df = df[df["word_count"] > 5]

    print(f"[TRANSFORM] {len(df)} registros após transformação.")
    return df

def load(df: pd.DataFrame, output_path: str) -> None:
    """Carrega os dados transformados em CSV."""
    print(f"[LOAD] Salvando em {output_path}...")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8")
    print(f"[LOAD] {len(df)} registros salvos com sucesso!")

def save_log(status: str, records: int, error: str = None) -> None:
    """Salva log da execução."""
    os.makedirs("output", exist_ok=True)
    log = {
        "timestamp": datetime.now().isoformat(),
        "status": status,
        "records_processed": records,
        "error": error
    }
    with open(LOG_FILE, "w") as f:
        json.dump(log, f, indent=2)

def run_etl():
    """Pipeline ETL principal."""
    print("=" * 40)
    print("  ETL PIPELINE - Posts API")
    print("=" * 40)
    
    try:
        data = extract(API_URL)
        df = transform(data)
        load(df, OUTPUT_FILE)
        save_log("SUCCESS", len(df))
        print("\n✅ ETL concluído com sucesso!")
        print(f"📊 Preview dos dados:")
        print(df[["post_id", "user_id", "title", "word_count"]].head())
    except Exception as e:
        save_log("FAILED", 0, str(e))
        print(f"\n❌ Erro no ETL: {e}")

if __name__ == "__main__":
    run_etl()