import pandas as pd

# Raw data
raw = pd.read_csv("payments_raw.csv")


# Dimension: Payment Method

dim_payment_method = (
    raw[["payment_method"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

dim_payment_method["payment_method_id"] = dim_payment_method.index + 1


# Fact Table

fact_payments = raw.merge(
    dim_payment_method,
    on="payment_method",
    how="left"
)

fact_payments = fact_payments[[
    "transaction_id",
    "user_id",
    "merchant_id",
    "payment_method_id",
    "amount",
    "status",
    "created_at"
]]

# Save outputs
dim_payment_method.to_csv("dim_payment_method.csv", index=False)
fact_payments.to_csv("fct_payments.csv", index=False)

print("✅ Datamart tables created")

