import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "sample_sales.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_FILE = OUTPUT_DIR / "sales_summary.csv"


def load_data(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["sales_amount"] = df["quantity"] * df["unit_price"]
    df["order_date"] = pd.to_datetime(df["order_date"])
    df = df.dropna(subset=["customer_id", "product_id"])
    return df


def aggregate_data(df: pd.DataFrame) -> pd.DataFrame:
    summary = (
        df.groupby(["region", "product_name"])
        .agg(
            total_quantity=("quantity", "sum"),
            total_sales=("sales_amount", "sum"),
            average_price=("unit_price", "mean"),
        )
        .reset_index()
    )
    return summary.sort_values(["region", "total_sales"], ascending=[True, False])


def save_data(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def main() -> None:
    df = load_data(INPUT_FILE)
    df = transform_data(df)
    summary = aggregate_data(df)
    save_data(summary, OUTPUT_FILE)
    print(f"Saved summary to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
