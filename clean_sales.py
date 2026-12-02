"""Reproduces the cleaning steps on messy_sales.xlsx (needs: pip install pandas openpyxl)."""
import pandas as pd
df = pd.read_excel("messy_sales.xlsx")
df = df.drop_duplicates(subset="OrderID")
df["Customer"] = df["Customer"].str.strip().str.title()
df["City"] = df["City"].fillna("Unknown").str.strip().str.title()
df["UnitPrice"] = (df["UnitPrice"].astype(str).str.replace(" EGP", "").str.replace(",", "").astype(int))
df["OrderDate"] = pd.to_datetime(df["OrderDate"], format="mixed", dayfirst=True)
df["Qty"] = pd.to_numeric(df["Qty"], errors="coerce")
df["Total"] = df["Qty"] * df["UnitPrice"]
df.sort_values("OrderID").to_excel("clean_sales_py.xlsx", index=False)
