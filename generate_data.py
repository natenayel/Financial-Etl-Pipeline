import csv
import random
from datetime import date, timedelta

random.seed(42)

N_ROWS = 5000
START = date(2026, 1, 1)

shops = [
    ("Costa Coffee", "Leicester", 2.5, 6.0),
    ("Tesco", "Leicester", 8.0, 90.0),
    ("Sainsburys", "Leicester", 6.0, 70.0),
    ("Uber", "Leicester", 5.0, 35.0),
    ("Amazon", "Birmingham", 5.0, 120.0),
    ("Deliveroo", "London", 12.0, 45.0),
    ("TfL", "London", 2.0, 15.0),
    ("Spotify", "Leicester", 10.99, 10.99),
    ("Greggs", "Nottingham", 2.0, 8.0),
]

rows = []
answer_key = []

for i in range(1, N_ROWS + 1):
    txn_id = f"T{i:05d}"
    day = START + timedelta(days=random.randint(0, 330))
    time = f"{random.randint(7, 22):02d}:{random.randint(0, 59):02d}"

    if random.random() < 0.04:
        retailer, location = "Employer Payroll", "Leicester"
        amount = 1250.00
    else:
        retailer, location, low, high = random.choice(shops)
        amount = -round(random.uniform(low, high), 2)

    row = {
        "transaction_id": txn_id,
        "date": day.isoformat(),
        "time": time,
        "location": location,
        "retailer": retailer,
        "amount": amount,
    }

    # Corrupt some rows on purpose, and record what we did
    if random.random() < 0.02:
        row["amount"] = ""
        answer_key.append((txn_id, "missing amount"))
    elif random.random() < 0.01:
        row["amount"] = "N/A"
        answer_key.append((txn_id, "non-numeric amount"))
    elif random.random() < 0.01:
        row["amount"] = f"£{abs(amount):.2f}"
        answer_key.append((txn_id, "currency symbol in amount"))
    elif random.random() < 0.005:
        row["amount"] = -round(random.uniform(4000, 9000), 2)
        answer_key.append((txn_id, "suspicious outlier"))

    if random.random() < 0.03:
        row["date"] = day.strftime("%d/%m/%Y")
        answer_key.append((txn_id, "date format"))

    if random.random() < 0.01:
        row["retailer"] = ""
        answer_key.append((txn_id, "missing retailer"))

    rows.append(row)

    if random.random() < 0.01:
        rows.append(row.copy())
        answer_key.append((txn_id, "duplicate transaction id"))

with open("transactions.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

with open("answer_key.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["transaction_id", "problem"])
    writer.writerows(answer_key)

print(f"Wrote {len(rows)} rows and {len(answer_key)} planted problems.")
