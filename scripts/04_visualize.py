import sys
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Windows consoles default to cp1252, which cannot encode the ✓ status glyphs.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

plt.style.use("ggplot")

INPUT = "./data/latam_finanzas_clean.csv"
OUTPUT = "./charts/"
SOURCE_NOTE = "Source: Encuesta de Bienestar Financiero LatAm 2025, Futuro Digital LatAm"

# A clean, non-default categorical palette (used for country coloring)
COUNTRY_COLORS = {
    "México": "#2E86AB",
    "Colombia": "#A23B72",
    "Argentina": "#F18F01",
    "Chile": "#C73E1D",
    "Perú": "#3B1F2B",
    "Brasil": "#588157",
}


def load_dataset():
    return pd.read_csv(INPUT)


def create_ai_groups(df):
    bins = [-1, 3, 10, float("inf")]
    labels = ["Low", "Medium", "High"]
    df["grupo_ia"] = pd.cut(
        df["horas_herramientas_ia_semana"],
        bins=bins,
        labels=labels
    )
    return df


def add_source_note(fig):
    fig.text(0.5, 0.01, SOURCE_NOTE, ha="center", fontsize=8, color="gray")


# 1. Income by country -> box plot, sorted by median, horizontal
def chart_income_by_country(df):
    order = (
        df.groupby("pais")["ingreso_mensual_usd"]
        .median()
        .sort_values(ascending=True)  # ascending so highest ends up on top in barh-style layout
        .index
    )
    data = [df.loc[df["pais"] == pais, "ingreso_mensual_usd"] for pais in order]

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.boxplot(data, vert=False, tick_labels=order, patch_artist=True,
               boxprops=dict(facecolor="#2E86AB", alpha=0.7))
    ax.set_title("Income Distribution by Country")
    ax.set_xlabel("Monthly Income (USD)")
    ax.set_ylabel("Country")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    add_source_note(fig)
    plt.savefig(OUTPUT + "01_income_by_country.png", dpi=150)
    plt.close()


# 2. Age vs savings -> scatter + trend line, colored by country
def chart_age_vs_savings(df):
    fig, ax = plt.subplots(figsize=(9, 6))

    for pais, group in df.groupby("pais"):
        ax.scatter(group["edad"], group["ahorro_mensual_usd"],
                   label=pais, alpha=0.7,
                   color=COUNTRY_COLORS.get(pais, "#333333"))

    # Linear regression trend line over full dataset
    x = df["edad"].values
    y = df["ahorro_mensual_usd"].values
    coeffs = np.polyfit(x, y, 1)
    trend_x = np.linspace(x.min(), x.max(), 100)
    trend_y = np.polyval(coeffs, trend_x)
    ax.plot(trend_x, trend_y, color="black", linestyle="--", linewidth=2, label="Trend")

    ax.set_title("Age vs Monthly Savings")
    ax.set_xlabel("Age")
    ax.set_ylabel("Monthly Savings (USD)")
    ax.legend(loc="upper left", fontsize=8, ncol=2)
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    add_source_note(fig)
    plt.savefig(OUTPUT + "02_age_vs_savings.png", dpi=150)
    plt.close()


# 3. Spending breakdown -> horizontal bar, sorted highest to lowest
def chart_spending_breakdown(df):
    spending = pd.Series({
        "Housing": df["gasto_vivienda_usd"].mean(),
        "Food": df["gasto_alimentacion_usd"].mean(),
        "Transport": df["gasto_transporte_usd"].mean(),
        "Entertainment": df["gasto_entretenimiento_usd"].mean(),
        "Education": df["gasto_educacion_usd"].mean(),
        "Health": df["gasto_salud_usd"].mean(),
    })
    pct = (spending / df["ingreso_mensual_usd"].mean() * 100).sort_values(ascending=True)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(pct.index, pct.values, color="#2E86AB")
    ax.set_title("Average Spending Breakdown (% of Income)")
    ax.set_xlabel("Percentage of Income")
    for i, v in enumerate(pct.values):
        ax.text(v + 0.3, i, f"{v:.1f}%", va="center", fontsize=9)
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    add_source_note(fig)
    plt.savefig(OUTPUT + "03_spending_breakdown.png", dpi=150)
    plt.close()


# 4. Financial satisfaction by AI usage -> bar chart with value labels
def chart_ai_satisfaction(df):
    satisfaction = (
        df.groupby("grupo_ia", observed=True)["satisfaccion_financiera"]
        .mean()
        .reindex(["Low", "Medium", "High"])
    )

    fig, ax = plt.subplots(figsize=(7, 5))
    bars = ax.bar(satisfaction.index, satisfaction.values, color="#588157")
    ax.set_title("Financial Satisfaction by AI Usage Group")
    ax.set_xlabel("AI Usage Group")
    ax.set_ylabel("Average Satisfaction Score (1-5)")
    ax.set_ylim(0, 5.5)
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, height + 0.05,
                f"{height:.2f}", ha="center", fontsize=10, fontweight="bold")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    add_source_note(fig)
    plt.savefig(OUTPUT + "04_satisfaction_by_ai_usage.png", dpi=150)
    plt.close()


# 5. Housing burden by country -> horizontal bar, sorted highest to lowest, red-to-green gradient
def chart_housing_burden(df):
    housing = (
        (df["gasto_vivienda_usd"] / df["ingreso_mensual_usd"])
        .groupby(df["pais"])
        .mean()
        .sort_values(ascending=True)  # ascending here so highest burden renders at top of barh
        * 100
    )

    # Red (high burden) to green (low burden) gradient based on rank
    cmap = plt.get_cmap("RdYlGn_r")
    norm_vals = (housing - housing.min()) / (housing.max() - housing.min())
    colors = [cmap(v) for v in norm_vals]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(housing.index, housing.values, color=colors)
    ax.set_title("Housing Cost as % of Income by Country")
    ax.set_xlabel("Percentage of Income")
    for i, v in enumerate(housing.values):
        ax.text(v + 0.3, i, f"{v:.1f}%", va="center", fontsize=9)
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    add_source_note(fig)
    plt.savefig(OUTPUT + "05_housing_burden_by_country.png", dpi=150)
    plt.close()


def main():
    print("Loading dataset...")
    df = load_dataset()
    df = create_ai_groups(df)

    chart_income_by_country(df)
    print("✓ Chart 1")

    chart_age_vs_savings(df)
    print("✓ Chart 2")

    chart_spending_breakdown(df)
    print("✓ Chart 3")

    chart_ai_satisfaction(df)
    print("✓ Chart 4")

    chart_housing_burden(df)
    print("✓ Chart 5")

    print("\nAll visualizations generated successfully!")


if __name__ == "__main__":
    main()
