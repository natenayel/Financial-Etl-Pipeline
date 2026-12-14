import pandas as pd

df = pd.read_csv("transactions.csv", keep_default_na=False, na_values=[""])
df["amount_raw"] = df["amount"]
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df.info()
df["problem"] = ""
df.loc[df["amount_raw"].isna(), "problem"] = "missing amount"
df.loc[df["amount_raw"].str.contains("£", na=False), "problem"] = "currency symbol in amount"
df.loc[df["amount_raw"] == "N/A", "problem"] = "non_numeric amount"
df.loc[df["transaction_id"].duplicated(), "problem"] = "duplicated transaction id"
df.loc[df['date'].str.contains("/", na=False), "problem"] = "date format"
df["missing_amount"] = df["amount_raw"].isna()
df["currency_symbol"] = df["amount_raw"].str.contains("£", na=False)
df["non_numeric"] = df["amount_raw"] == "N/A"
df["duplicated_id"] = df["transaction_id"].duplicated()
df["missing_retailer"] = df["retailer"].isna()
df["date_check"] = df["date"].str.contains("/", na=False)
df["reasons"] = ""
df.loc[df["missing_amount"], "reasons"] += "missing amount;"
df.loc[df["duplicated_id"], "reasons"] += "duplicated id;"
df.loc[df["currency_symbol"], "reasons"] += "currency symbol;"
df.loc[df["non_numeric"], "reasons"] += "non-numeric amount;"
df.loc[df["missing_retailer"], "reasons"] += "missing_retailer;"
df.loc[df["date_check"], "reasons"] += "date_format;"
print(df["problem"].value_counts())
quarantine = df[df["reasons"] != ""]
good_rows = df[df["reasons"] == ""]
print(len(good_rows))
print(len(quarantine))
print(len(good_rows) + len(quarantine) == len(df))
quarantine.to_csv("quarantine.csv", index=False)
print(df["transaction_id"].duplicated().sum())
print(df["non_numeric"].sum())
print(df["duplicated_id"].sum())
print(df.loc[df["missing_amount"], ["transaction_id", "reasons"]].head())
print(df[df["reasons"].str.count(";") > 1].head())
print(df["missing_retailer"].sum())
print(df.loc[df["missing_retailer"], ["transaction_id", "retailer", "reasons"]].head())
print(quarantine["missing_retailer"].sum())
print(df["date_check"].sum())
print(df.loc[df["date_check"], ["transaction_id", "date", "reasons"]].head())