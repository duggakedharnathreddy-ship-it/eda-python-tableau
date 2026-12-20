"""
Exploratory Data Analysis (EDA) on E-Commerce Orders Dataset
-------------------------------------------------------------
Uses pandas, matplotlib, and seaborn to audit data quality, compute key
business metrics, identify trends, save charts, and export Tableau-ready CSVs.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "data" / "ecommerce_orders.csv"
OUTPUT_DIR = ROOT_DIR / "outputs"


def load_and_clean(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["order_date"])

    print("=== DATASET OVERVIEW ===")
    print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print("\nMissing values per column:")
    print(df.isna().sum())
    print(f"\nDuplicate rows: {df.duplicated().sum()}")

    # Deduplicate and standardize text columns
    df = df.drop_duplicates().copy()
    for col in ["region", "category", "sub_category", "product_name", "customer_segment", "shipping_mode"]:
        df[col] = df[col].astype(str).str.strip()

    # Derived features for trend & profitability analysis
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)
    df["order_quarter"] = "Q" + df["order_date"].dt.quarter.astype(str)
    df["day_of_week"] = df["order_date"].dt.day_name()
    df["profit_margin_pct"] = (df["profit"] / df["revenue"].replace(0, pd.NA) * 100).round(2)

    return df


def print_summary_statistics(df: pd.DataFrame) -> None:
    print("\n=== NUMERIC SUMMARY STATISTICS ===")
    cols = ["quantity", "unit_price", "discount_pct", "revenue", "profit", "profit_margin_pct", "customer_rating"]
    print(df[cols].describe().round(2))

    # IQR Outlier Check on Revenue
    q1 = df["revenue"].quantile(0.25)
    q3 = df["revenue"].quantile(0.75)
    iqr = q3 - q1
    upper = q3 + 1.5 * iqr
    lower = max(0, q1 - 1.5 * iqr)
    outliers = df[(df["revenue"] < lower) | (df["revenue"] > upper)]
    print(f"\nRevenue IQR bounds: [{lower:.2f}, {upper:.2f}] -> {len(outliers)} outlier orders")

    print("\n=== TOP 5 PRODUCTS BY REVENUE ===")
    top_products = (
        df.groupby("product_name", as_index=False)[["quantity", "revenue", "profit"]]
        .sum()
        .sort_values("revenue", ascending=False)
        .head(5)
    )
    print(top_products.to_string(index=False))

    print("\n=== REGIONAL PERFORMANCE ===")
    reg_summary = (
        df.groupby("region", as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            revenue=("revenue", "sum"),
            profit=("profit", "sum"),
            avg_rating=("customer_rating", "mean"),
        )
        .sort_values("revenue", ascending=False)
    )
    print(reg_summary.round(2).to_string(index=False))


def export_tableau_tables(df: pd.DataFrame, out_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    out_dir.mkdir(parents=True, exist_ok=True)

    df.to_csv(out_dir / "cleaned_orders.csv", index=False)

    monthly = (
        df.groupby("order_month", as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            units_sold=("quantity", "sum"),
            revenue=("revenue", "sum"),
            profit=("profit", "sum"),
            avg_discount_pct=("discount_pct", "mean"),
            avg_rating=("customer_rating", "mean"),
        )
        .sort_values("order_month")
    )
    monthly["profit_margin_pct"] = (monthly["profit"] / monthly["revenue"] * 100).round(2)
    monthly.round(2).to_csv(out_dir / "monthly_summary.csv", index=False)

    region_cat = (
        df.groupby(["region", "category", "customer_segment"], as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            revenue=("revenue", "sum"),
            profit=("profit", "sum"),
            avg_discount_pct=("discount_pct", "mean"),
        )
    )
    region_cat.round(2).to_csv(out_dir / "region_category_summary.csv", index=False)

    return monthly, region_cat


def generate_charts(df: pd.DataFrame, monthly: pd.DataFrame, out_dir: Path) -> None:
    sns.set_theme(style="whitegrid")

    # 1. Monthly Revenue & Profit Trend
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(monthly["order_month"], monthly["revenue"], marker="o", label="Revenue", linewidth=2)
    ax.plot(monthly["order_month"], monthly["profit"], marker="s", label="Profit", linewidth=2)
    ax.set_title("Monthly Revenue vs. Profit (2025)")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount")
    ax.tick_params(axis="x", rotation=45)
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "monthly_revenue_profit.png", dpi=150)
    plt.close(fig)

    # 2. Category Profit by Region
    fig, ax = plt.subplots(figsize=(9, 5))
    pivot = df.pivot_table(index="region", columns="category", values="profit", aggfunc="sum")
    pivot.plot(kind="bar", ax=ax)
    ax.set_title("Total Profit by Region and Category")
    ax.set_xlabel("Region")
    ax.set_ylabel("Total Profit")
    ax.tick_params(axis="x", rotation=0)
    fig.tight_layout()
    fig.savefig(out_dir / "category_profit_by_region.png", dpi=150)
    plt.close(fig)

    # 3. Correlation Heatmap
    num_cols = ["quantity", "unit_price", "discount_pct", "revenue", "profit", "customer_rating"]
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.heatmap(df[num_cols].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
    ax.set_title("Correlation Matrix of Numeric Features")
    fig.tight_layout()
    fig.savefig(out_dir / "correlation_heatmap.png", dpi=150)
    plt.close(fig)

    # 4. Discount vs. Profit Margin
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, x="discount_pct", y="profit_margin_pct", ax=ax)
    ax.set_title("Profit Margin Distribution by Discount Level")
    ax.set_xlabel("Discount (%)")
    ax.set_ylabel("Profit Margin (%)")
    fig.tight_layout()
    fig.savefig(out_dir / "discount_vs_profit.png", dpi=150)
    plt.close(fig)


def main() -> None:
    df = load_and_clean(DATA_PATH)
    print_summary_statistics(df)
    monthly, _ = export_tableau_tables(df, OUTPUT_DIR)
    generate_charts(df, monthly, OUTPUT_DIR)
    print(f"\nExported Tableau CSVs and charts to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
