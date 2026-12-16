import os
import pandas as pd

file_path = "online_retail_II.csv"  
if file_path.endswith(".xlsx"):
    sheets = pd.read_excel(file_path, sheet_name=None)
    df = pd.concat(sheets.values(), ignore_index=True)
else:
    df = pd.read_csv(file_path, encoding="latin1")

df.columns = [col.strip().replace(" ", "_") for col in df.columns]
print("عدد الصفوف قبل التنظيف:", len(df))
df = df.dropna(subset=["Customer_ID"]).copy()
df["Customer_ID"] = df["Customer_ID"].astype(int).astype(str)

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df = df.dropna(subset=["InvoiceDate"])

df["Invoice"] = df["Invoice"].astype(str)
is_return = df["Invoice"].str.startswith("C") | (df["Quantity"] <= 0) | (df["Price"] <= 0)

returns_df = df[is_return].copy()
clean_df = df[~is_return].copy()

clean_df["Total_Price"] = clean_df["Quantity"] * clean_df["Price"]
clean_df = clean_df.drop_duplicates()

print("عدد الصفوف بعد التنظيف:", len(clean_df))
print("عدد صفوف المرتجعات المفصولة:", len(returns_df))
snapshot_date = clean_df["InvoiceDate"].max() + pd.Timedelta(days=1)

rfm = clean_df.groupby("Customer_ID").agg(
    Recency=("InvoiceDate", lambda x: (snapshot_date - x.max()).days),
    Frequency=("Invoice", "nunique"),
    Monetary=("Total_Price", "sum")
).reset_index()

rfm["R_Score"] = pd.qcut(rfm["Recency"], 5, labels=[5, 4, 3, 2, 1], duplicates="drop").astype(int)
rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["M_Score"] = pd.qcut(rfm["Monetary"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["RFM_Score"] = rfm["R_Score"].astype(str) + rfm["F_Score"].astype(str) + rfm["M_Score"].astype(str)

def segment_customer(row):
    if row["R_Score"] >= 4 and row["F_Score"] >= 4:
        return "Champions"
    elif row["R_Score"] >= 3 and row["F_Score"] >= 3:
        return "Loyal Customers"
    elif row["R_Score"] >= 4 and row["F_Score"] < 3:
        return "Potential Loyalists"
    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk"
    else:
        return "Lost / Low Engagement"

rfm["Segment"] = rfm.apply(segment_customer, axis=1)
clean_df["Invoice_Month"] = clean_df["InvoiceDate"].dt.to_period("M").dt.to_timestamp()
clean_df["Cohort_Month"] = clean_df.groupby("Customer_ID")["Invoice_Month"].transform("min")

year_diff = clean_df["Invoice_Month"].dt.year - clean_df["Cohort_Month"].dt.year
month_diff = clean_df["Invoice_Month"].dt.month - clean_df["Cohort_Month"].dt.month
clean_df["Cohort_Index"] = year_diff * 12 + month_diff

cohort_data = clean_df.groupby(["Cohort_Month", "Cohort_Index"])["Customer_ID"].nunique().reset_index()
cohort_data = cohort_data.rename(columns={"Customer_ID": "Active_Customers"})

cohort_sizes = cohort_data[cohort_data["Cohort_Index"] == 0][["Cohort_Month", "Active_Customers"]].rename(
    columns={"Active_Customers": "Cohort_Size"}
)
cohort_data = cohort_data.merge(cohort_sizes, on="Cohort_Month", how="left")
cohort_data["Retention_Rate"] = (cohort_data["Active_Customers"] / cohort_data["Cohort_Size"]).round(4)

os.makedirs("cleaned_data", exist_ok=True)
clean_df.to_csv("cleaned_data/cleaned_transactions.csv", index=False)
rfm.to_csv("cleaned_data/rfm_segments.csv", index=False)
cohort_data.to_csv("cleaned_data/cohort_retention.csv", index=False)

print("تم حفظ الملفات بنجاح داخل فولدر cleaned_data!")