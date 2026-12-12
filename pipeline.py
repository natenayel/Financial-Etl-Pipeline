import pandas as pd

df = pd.read_csv("transactions.csv", keep_default_na=False, na_values=[""])
df["amount_raw"] = df["amount"]
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df.info()
df["problem"] = ""
df.loc[df["amount_raw"].isna(), "problem"] = "missing amount"
df.loc[df["amount_raw"].str.contains("£", na=False), "problem"] = "currency symbol in amount"
df.loc[df["amount_raw"] == "N/A", "problem"] = "non-numeric amount"
df.loc[df["transaction_id"].duplicated(), "problem"] = "duplicated transaction id"
print(df["problem"].value_counts())
quarantine = df[df["problem"] != ""]
good_rows = df[df["problem"] == ""]
print(len(good_rows))
print(len(quarantine))
print(len(good_rows) + len(quarantine) == len(df))
quarantine.to_csv("quarantine.csv", index=False)
print(df["transaction_id"].duplicated().sum())
print(df.drop(columns="problem").duplicated().sum())