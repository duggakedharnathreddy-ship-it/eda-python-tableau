# Exploratory Data Analysis with Python and Tableau

Exploratory data analysis (EDA) workflow using **Python (`pandas`, `matplotlib`, `seaborn`)** to inspect, summarize, and export clean analytical tables and charts, paired with a step-by-step **Tableau** interactive dashboard guide.

> **Note:** This repository includes the sample e-commerce dataset, Python EDA script, and Tableau dashboard build guide. To publish a native `.twbx` workbook, run `src/eda_analysis.py` to produce the `outputs/` summary CSVs and follow `tableau/dashboard_guide.md` in Tableau Desktop or Tableau Public.

## Workflow

1. **Data Audit** — shape, data types, missing values, duplicates, and descriptive statistics.
2. **Feature Engineering** — extract `year_month`, `quarter`, `day_of_week`, and `profit_margin_pct`.
3. **Outlier & Correlation Analysis** — IQR-based revenue outlier checks and numeric feature correlations.
4. **Aggregations** — monthly trends, regional performance, category & sub-category profitability, discount-vs-profit analysis.
5. **Tableau Handoff** — export clean analytical CSVs to `outputs/` ready for drag-and-drop dashboarding.

## Sample Dataset

- [`data/ecommerce_orders.csv`](data/ecommerce_orders.csv) contains **240 synthetic e-commerce orders** across 2025 covering 4 regions (`North`, `South`, `East`, `West`), 4 categories (`Electronics`, `Home Office`, `Stationery`, `Networking`), 3 customer segments, shipping modes, discounts, revenue, profit, and customer ratings.

## Repository Structure

```text
eda-python-tableau/
├── data/
│   └── ecommerce_orders.csv      # Synthetic e-commerce dataset (240 rows)
├── src/
│   └── eda_analysis.py           # Complete pandas EDA script & chart/CSV exporter
├── tableau/
│   └── dashboard_guide.md        # Step-by-step Tableau dashboard specification
├── outputs/                      # Generated CSV summaries & PNG charts (created on run)
├── requirements.txt              # Python dependencies
├── .gitignore
└── README.md
```

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the EDA pipeline:
   ```bash
   python src/eda_analysis.py
   ```
3. Review the printed console summaries and generated files in `outputs/`:
   - `cleaned_orders.csv`
   - `monthly_summary.csv`
   - `region_category_summary.csv`
   - `monthly_revenue_profit.png`
   - `category_profit_by_region.png`
   - `correlation_heatmap.png`
   - `discount_vs_profit.png`
4. Open Tableau Desktop / Public and follow [`tableau/dashboard_guide.md`](tableau/dashboard_guide.md).

## Author

**D. Kedharnath Reddy** — B.Tech ECE, Saveetha Institute of Medical and Technical Sciences, Chennai
- GitHub: [@duggakedharnathreddy-ship-it](https://github.com/duggakedharnathreddy-ship-it)
- LinkedIn: [kedarnadh-reddy-3b8ba0254](https://www.linkedin.com/in/kedarnadh-reddy-3b8ba0254)
