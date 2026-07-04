import pandas as pd
from scipy import stats

INPUT = "./data/latam_finanzas_clean.csv"


def main():
    df = pd.read_csv(INPUT)

    print("=" * 60)
    print("1. INCOME BY COUNTRY")
    print("=" * 60)
    income = (
        df.groupby("pais")["ingreso_mensual_usd"]
        .agg(["median", "mean", "min", "max", "std"])
        .sort_values("median", ascending=False)
    )
    print(income.round(1))

    print("\n" + "=" * 60)
    print("2. AGE VS SAVINGS")
    print("=" * 60)
    bins = [17, 22, 25, 28, 32]
    labels = ["18-22", "23-25", "26-28", "29-32"]
    df["age_group"] = pd.cut(df["edad"], bins=bins, labels=labels)
    age_group = df.groupby("age_group", observed=True).apply(
        lambda g: pd.Series({
            "avg_savings": g["ahorro_mensual_usd"].mean(),
            "savings_rate_%": (g["ahorro_mensual_usd"] / g["ingreso_mensual_usd"] * 100).mean(),
        })
    )
    print(age_group.round(2))

    print("\n" + "=" * 60)
    print("3. SPENDING BREAKDOWN")
    print("=" * 60)
    categories = {
        "Housing": "gasto_vivienda_usd",
        "Food": "gasto_alimentacion_usd",
        "Transport": "gasto_transporte_usd",
        "Entertainment": "gasto_entretenimiento_usd",
        "Education": "gasto_educacion_usd",
        "Healthcare": "gasto_salud_usd",
    }
    avg_income = df["ingreso_mensual_usd"].mean()
    spend = pd.Series(
        {k: df[v].mean() / avg_income * 100 for k, v in categories.items()}
    ).sort_values(ascending=False)
    print(spend.round(2))

    print("\n" + "=" * 60)
    print("4. CREDIT CARD HOLDERS VS NON-HOLDERS")
    print("=" * 60)
    cc = df.groupby("tiene_tarjeta_credito").agg(
        avg_income=("ingreso_mensual_usd", "mean"),
        avg_food=("gasto_alimentacion_usd", "mean"),
        avg_entertainment=("gasto_entretenimiento_usd", "mean"),
        avg_savings=("ahorro_mensual_usd", "mean"),
    )
    print(cc.round(2))
    si, no = cc.loc[True], cc.loc[False]
    for col in cc.columns:
        diff = (si[col] - no[col]) / no[col] * 100
        print(f"{col} % diff (holders vs non-holders): {diff:.1f}%")

    print("\n" + "=" * 60)
    print("5. AI USAGE VS SATISFACTION")
    print("=" * 60)
    bins_ai = [-1, 3, 10, 100]
    labels_ai = ["Low", "Medium", "High"]
    df["grupo_ia"] = pd.cut(df["horas_herramientas_ia_semana"], bins=bins_ai, labels=labels_ai)
    ai = (
        df.groupby("grupo_ia", observed=True)
        .agg(count=("id", "count"), avg_satisfaction=("satisfaccion_financiera", "mean"),
             avg_income=("ingreso_mensual_usd", "mean"))
        .reindex(["Low", "Medium", "High"])
    )
    print(ai.round(2))
    r, p = stats.pearsonr(df["horas_herramientas_ia_semana"], df["satisfaccion_financiera"])
    print(f"\nPearson correlation (hours vs satisfaction): r={r:.3f}, p={p:.4f}")

    print("\n" + "=" * 60)
    print("6. HOUSING BURDEN BY COUNTRY")
    print("=" * 60)
    housing_burden = (
        (df["gasto_vivienda_usd"] / df["ingreso_mensual_usd"] * 100)
        .groupby(df["pais"])
        .mean()
        .sort_values(ascending=False)
    )
    print(housing_burden.round(2))

    print("\n" + "=" * 60)
    print("7. NEGATIVE-SAVINGS RISK GROUP (ahorro_negativo)")
    print("=" * 60)
    n_neg = int(df["ahorro_negativo"].sum())
    print(f"Size: {n_neg} of {len(df)} ({n_neg / len(df):.1%})")
    risk = df.groupby("ahorro_negativo").agg(
        avg_income=("ingreso_mensual_usd", "mean"),
        avg_debt=("deuda_total_usd", "mean"),
        pct_with_debt=("tiene_deuda", "mean"),
        avg_satisfaction=("satisfaccion_financiera", "mean"),
    )
    risk["housing_burden_%"] = (
        df.groupby("ahorro_negativo")
        .apply(lambda g: (g["gasto_vivienda_usd"] / g["ingreso_mensual_usd"] * 100).mean())
    )
    risk["pct_with_debt"] = risk["pct_with_debt"] * 100
    print(risk.round(2))
    print("\nBy country (share with negative savings):")
    by_country = (
        df.groupby("pais")["ahorro_negativo"].mean().mul(100).sort_values(ascending=False)
    )
    print(by_country.round(1))


if __name__ == "__main__":
    main()
