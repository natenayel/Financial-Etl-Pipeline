import pandas as pd

df = pd.read_csv("transactions.csv", keep_default_na=False, na_values=[""])
df["amount_raw"] = df["amount"]
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df.info()
print(df["amount"].isna().sum())
print(df["amount_raw"].str.contains("£", na=False).sum())
df["problem"] = ""
df.loc[df["amount_raw"].isna(), "problem"] = "missing amount"
df.loc[df["amount_raw"].str.contains("£", na=False), "problem"] = "currency symbol in amount"
df.loc[df["amount_raw"] == "N/A", "problem"] = "non-numeric amount"
print(df["problem"].value_counts())
quarantine = df[df["problem"] != ""]
good_rows = df[df["problem"] == ""]
print(len(good_rows))
print(len(quarantine))
print(len(good_rows) + len(quarantine) == len(df))