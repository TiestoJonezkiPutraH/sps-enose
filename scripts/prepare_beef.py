"""Convert the 12-sheet beef workbook into one CSV per cut.

Expected input: data/raw/e-nose_dataset_12_beef_cuts.xlsx
Output: data/processed/beef/<cut>.csv
"""
from pathlib import Path
import re
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "raw" / "e-nose_dataset_12_beef_cuts.xlsx"
OUTPUT = ROOT / "data" / "processed" / "beef"
EXPECTED = [
    "Minute", "TVC", "Label", "MQ135", "MQ136", "MQ137", "MQ138",
    "MQ2", "MQ3", "MQ4", "MQ5", "MQ6", "MQ8", "MQ9",
]


def safe_name(sheet: str) -> str:
    name = re.sub(r"^\d+\.", "", sheet)
    name = re.sub(r"[^A-Za-z0-9_-]+", "_", name).strip("_").lower()
    return name


def main() -> None:
    if not INPUT.exists():
        raise FileNotFoundError(
            f"Workbook tidak ditemukan: {INPUT}\n"
            "Salin workbook beef ke lokasi tersebut terlebih dahulu."
        )
    OUTPUT.mkdir(parents=True, exist_ok=True)
    book = pd.ExcelFile(INPUT)
    if len(book.sheet_names) != 12:
        raise ValueError(f"Diharapkan 12 worksheet, ditemukan {len(book.sheet_names)}")

    print(f"Workbook: {INPUT.name}")
    print(f"Jumlah worksheet: {len(book.sheet_names)}")
    for sheet in book.sheet_names:
        df = pd.read_excel(book, sheet_name=sheet)
        missing = [c for c in EXPECTED if c not in df.columns]
        if missing:
            raise ValueError(f"Kolom hilang pada {sheet}: {missing}")
        df = df[EXPECTED].copy()
        if df.empty:
            raise ValueError(f"Worksheet kosong: {sheet}")
        if df[EXPECTED].isna().any().any():
            print(f"PERINGATAN: nilai kosong ditemukan pada {sheet}")
        out = OUTPUT / f"{safe_name(sheet)}.csv"
        df.to_csv(out, index=False)
        print(
            f"{sheet:20s} rows={len(df):4d} labels={df['Label'].value_counts().sort_index().to_dict()} "
            f"TVC=[{df['TVC'].min():.5g}, {df['TVC'].max():.5g}] -> {out.name}"
        )
    print("Selesai. CSV tersimpan di data/processed/beef (folder ini tidak di-commit secara default).")


if __name__ == "__main__":
    main()
