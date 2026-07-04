import pandas as pd

INPUT = "./data/latam_finanzas_2025.csv"
OUTPUT = "./data/latam_finanzas_clean.csv"

BOOL_COLS = ["tiene_tarjeta_credito", "tiene_cuenta_ahorro", "tiene_deuda"]
BOOL_MAP = {"Sí": True, "Si": True, "No": False}


def main():
    df = pd.read_csv(INPUT, encoding="utf-8")
    rows_before = len(df)

    # --- Fix 1: standardize 'industria' inconsistencies ---
    print("--- industria BEFORE ---")
    print(sorted(df["industria"].dropna().unique()))

    industria_map = {
        "Tecnologia": "Tecnología",
        "tech": "Tecnología",
        "TECNOLOGÍA": "Tecnología",
    }
    df["industria"] = df["industria"].str.strip().replace(industria_map)

    print("--- industria AFTER ---")
    print(sorted(df["industria"].dropna().unique()))

    # --- Fix 2: convert text booleans ("Sí"/"No") to real booleans ---
    for col in BOOL_COLS:
        df[col] = df[col].str.strip().map(BOOL_MAP)
        unmapped = df[col].isnull().sum()
        if unmapped:
            print(f"WARNING: {col} has {unmapped} unmapped values")
    print(f"Converted {len(BOOL_COLS)} boolean columns to bool: {BOOL_COLS}")

    # --- Fix 3: missing values in gasto_salud_usd (~6.6%) ---
    # Low proportion -> impute with median rather than drop usable rows.
    n_missing = df["gasto_salud_usd"].isnull().sum()
    median_salud = df["gasto_salud_usd"].median()
    df["gasto_salud_usd"] = df["gasto_salud_usd"].fillna(median_salud)
    print(f"Filled {n_missing} missing gasto_salud_usd with median: {median_salud:.2f}")

    # --- Fix 4: flag negative savings (spending > income) as a risk group ---
    # These are legitimate values, NOT errors -> keep rows, add boolean flag.
    df["ahorro_negativo"] = df["ahorro_mensual_usd"] < 0
    n_neg = int(df["ahorro_negativo"].sum())
    print(f"Flagged {n_neg} rows with ahorro_negativo=True ({n_neg / len(df):.1%})")

    df.to_csv(OUTPUT, index=False, encoding="utf-8")

    # --- Verification ---
    print("\n--- Remaining nulls ---")
    remaining = df.isnull().sum()
    print(remaining[remaining > 0] if remaining.any() else "None")
    print("\n--- Boolean dtypes ---")
    print(df[BOOL_COLS].dtypes)
    print(f"\nRows before: {rows_before}, Rows after: {len(df)}")
    print(f"Clean dataset saved to {OUTPUT}")


if __name__ == "__main__":
    main()
