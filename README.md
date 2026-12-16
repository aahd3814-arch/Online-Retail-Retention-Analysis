# 🛒 Online Retail II — Customer Retention, Cohort & Churn Analysis

An end-to-end data analytics project analyzing customer purchasing behavior, segmentation, and retention dynamics using the **Online Retail II (UCI)** dataset. The workflow covers data cleaning and RFM/Cohort engineering in **Python**, relational storage in **MySQL**, and an interactive executive dashboard in **Power BI**.

---

## 📊 Dashboard Preview
![Executive Overview Dashboard](assets/dashboard_overview.png)
*(Make sure to place your dashboard screenshot inside an `assets/` folder or update the image path accordingly.)*

---

## 🎯 Business Objectives
1. **Customer Segmentation (RFM):** Classify customers into actionable groups (`Champions`, `Loyal Customers`, `Potential Loyalists`, `At Risk`, `Lost / Low Engagement`) based on Recency, Frequency, and Monetary value.
2. **Revenue Concentration vs. Customer Volume:** Compare segment headcount against actual revenue contribution to uncover high-value customer dependencies.
3. **Churn Risk Quantification:** Measure total revenue tied to `At Risk` customers to prioritize targeted win-back campaigns.
4. **Cohort Retention Tracking:** Evaluate monthly repeat-purchase rates across customer acquisition cohorts (`Cohort Index 0–12`).

---

## 🛠️ Tech Stack & Pipeline Architecture
- **Data Cleaning & Feature Engineering (`Python` — Pandas, NumPy):**
  - Removed missing `Customer_ID` entries, cancelled invoices (`Invoice` starting with `C`), and non-positive quantities/prices.
  - Calculated `Total_Price`, `Invoice_Month`, `Cohort_Month`, and `Cohort_Index`.
  - Computed customer-level **RFM scores** and segment labels (`rfm_segments.csv`), alongside the **Cohort Retention Matrix** (`cohort_retention.csv`).
- **Database Storage (`MySQL` & `SQLAlchemy`):**
  - Engineered a Python batch-upload script (`upload_to_mysql.py`) to load cleaned transaction tables and analytical summaries into a structured MySQL schema (`retail_retention_db`).
- **Data Modeling & Visualization (`Power BI Desktop` & `DAX`):**
  - Connected Power BI to MySQL and established a `1:*` relational model linking `rfm_segments` and `cleaned_transactions` on `Customer_ID`.
  - Built custom **DAX measures** (`Total Customers`, `Total Orders`, `Total Revenue`, `At-Risk Revenue`, `At-Risk Revenue %`, `Avg Retention Rate`).
  - Designed an interactive dark-themed executive dashboard with dynamic slicers (`Segment`, `Country`, `Cohort_Month`, `Invoice_Month`).

---

## 🔍 Key Insights & Findings
- **High Revenue Concentration:** While `Lost / Low Engagement` represents the largest share of customers by headcount, **`Champions` generate 66.54% (~$5.91M) of total revenue ($8.89M)**, highlighting strong reliance on top-tier repeat buyers.
- **Significant Churn Exposure:** Roughly **$1.48M (~16.6%)** of total revenue sits within the **`At Risk`** segment, presenting an immediate opportunity for automated retention and re-engagement campaigns.
- **Cohort Drop-Off Dynamics:** Overall average retention sits at **23.93%**, with the steepest drop occurring between **Month 0 and Month 1–2**, followed by noticeable seasonal purchasing surges in Q4 (October–November).

---

## 💡 Strategic Recommendations
1. **VIP Loyalty & Early Access for `Champions`:** Protect the core 66.5% revenue base through tiered perks, early product launches, and personalized outreach.
2. **Automated Win-Back Flows for `At Risk` Customers:** Trigger targeted discount incentives or reminder campaigns before high-value `At Risk` buyers transition into `Lost`.
3. **Second-Order Onboarding Nurture:** Introduce post-purchase follow-ups within the first 30–60 days to improve the Month 1–2 cohort drop-off.

---

## 📁 Repository Structure
```text
├── scripts/
│   ├── clean_retail.py   # Data preprocessing, RFM scoring & cohort matrix generation
│   └── upload_to_mysql.py            # Automated MySQL database ingestion script
├── dashboard/
│   └── customer_retention.pbix       # Interactive Power BI report file
├── assets/
│   └── dashboard_overview.png        # High-resolution screenshot of the dashboard
└── README.md
