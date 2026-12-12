import pandas as pd

df = pd.read_csv("transactions.csv")
df["amount_raw"] = df["amount"]
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df.info()
print(df["amount"].isna().sum())
good_rows = df[~df["amount"].isna()]
bad_rows = df[df["amount"].isna()]
print(good_rows.shape[0])
print(bad_rows.shape) 
print(good_rows.shape[0] + bad_rows.shape[0] == len(df))