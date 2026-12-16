import pandas as pd
from sqlalchemy import create_engine

# قراءة الملف المنظف
df = pd.read_csv("cleaned_data/cleaned_transactions.csv")

# الاتصال بقاعدة البيانات في XAMPP MySQL (افتراضياً user=root و password فاضي)
engine = create_engine("mysql+pymysql://root:@localhost:3306/retail_retention_db")

# رفع البيانات على دفعات عشان يكون سريع ومستقر
df.to_sql("cleaned_transactions", con=engine, if_exists="replace", index=False, chunksize=5000)

print("تم رفع البيانات بنجاح! عدد الصفوف:", len(df))
