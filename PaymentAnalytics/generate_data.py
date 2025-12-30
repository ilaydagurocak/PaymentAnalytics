from datetime import datetime, timedelta

import numpy as np
import pandas as pd

np.random.seed(42)

n = 1000

df = pd.DataFrame({
    "transaction_id": range(1, n + 1),
    "user_id": np.random.randint(1, 201, n),
    "merchant_id": np.random.randint(1, 51, n),
    "amount": np.random.randint(50, 5000, n),
    "payment_method": np.random.choice(["card", "wallet"], n),
    "status": np.random.choice(
        ["authorized", "captured", "refunded"],
        n,
        p=[0.2, 0.7, 0.1]
    ),
    "created_at": [
        datetime.now() - timedelta(days=int(x))
        for x in np.random.randint(0, 30, n)
    ]
})

df.to_csv("payments_raw.csv", index=False)
print("✅ payments_raw.csv created")
