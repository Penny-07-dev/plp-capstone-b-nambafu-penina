
import numpy as np
import pandas as pd
from pathlib import Path

# Reproducible random seed
rng = np.random.default_rng(2026)

# Save generated files inside the data folder
DATA_DIR = Path(__file__).resolve().parent

# --------------------------------
# 1. Generate 6,000 pseudonymised users
# --------------------------------

n_users = 6000

users = pd.DataFrame({
    "user_id": [f"PESA_{i:05d}" for i in range(1, n_users + 1)],
    "signup_date": (
        pd.Timestamp("2025-01-01")
        + pd.to_timedelta(rng.integers(0, 365, n_users), unit="D")
    ),
    "county": rng.choice(
        ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Kiambu",
         "Machakos", "Uasin Gishu", "Kakamega"],
        n_users
    ),
    "acquisition_channel": rng.choice(
        ["Referral", "Social Media", "Agent", "Search"],
        n_users
    )
})

# --------------------------------
# 2. Generate 30,000 transactions
# --------------------------------

n_transactions = 30000

selected_users = rng.integers(0, n_users, n_transactions)

signup_dates = users["signup_date"].iloc[selected_users].to_numpy()

transaction_dates = (
    pd.to_datetime(signup_dates)
    + pd.to_timedelta(
        rng.integers(0, 366, n_transactions), unit="D"
    )
)

transactions = pd.DataFrame({
    "txn_id": range(1, n_transactions + 1),
    "user_id": users["user_id"].iloc[selected_users].to_numpy(),
    "txn_date": transaction_dates,
    "product": rng.choice(
        ["Airtime", "Bill Pay", "Send Money", "Merchant Pay"],
        n_transactions,
        p=[0.30, 0.20, 0.35, 0.15]
    ),
    "amount": rng.lognormal(7, 0.8, n_transactions).round(2),
    "status": rng.choice(
        ["Successful", "Failed"],
        n_transactions,
        p=[0.94, 0.06]
    )
})

# --------------------------------
# 3. Introduce small data-quality issues
# --------------------------------

# Missing county values
missing_counties = rng.choice(users.index, 30, replace=False)
users.loc[missing_counties, "county"] = np.nan

# Missing product values
missing_products = rng.choice(
    transactions.index, 60, replace=False
)
transactions.loc[missing_products, "product"] = np.nan

# Add 30 duplicate transaction records for cleaning practice
transactions = pd.concat(
    [transactions, transactions.iloc[:30]],
    ignore_index=True
)

# --------------------------------
# 4. Save datasets
# --------------------------------

users["signup_date"] = users["signup_date"].dt.strftime("%Y-%m-%d")
transactions["txn_date"] = transactions["txn_date"].dt.strftime("%Y-%m-%d")

users.to_csv(DATA_DIR / "users.csv", index=False)
transactions.to_csv(DATA_DIR / "transactions.csv", index=False)

print("PesaPap datasets generated successfully!")
print("Users:", users.shape)
print("Transactions:", transactions.shape)
