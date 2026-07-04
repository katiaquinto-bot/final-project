import pandas as pd

INPUT = "./data/latam_finanzas_2025.csv"


def main():
    df = pd.read_csv(INPUT)

    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

    print("\n--- Column dtypes ---")
    print(df.dtypes)

    print("\n--- Missing values (sorted) ---")
    print(df.isnull().sum().sort_values(ascending=False))

    print("\n--- Numeric summary ---")
    print(df.describe().round(2))

    categorical_cols = [
        "pais", "industria", "ocupacion", "meta_financiera",
        "tiene_tarjeta_credito", "tiene_cuenta_ahorro", "tiene_deuda",
    ]
    for col in categorical_cols:
        print(f"\n--- {col} unique values ---")
        print(df[col].value_counts())


if __name__ == "__main__":
    main()
