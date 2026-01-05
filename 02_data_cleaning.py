import pandas as pd
import numpy as np

df = pd.read_csv("master_loan_risk_dataset.csv")

# Handle missing values
df['disbursed_amount'] = df['disbursed_amount'].fillna(0)
df['emi_amount'] = df['emi_amount'].fillna(0)
df['emi_due'] = df['emi_due'].fillna(0)
df['missed_payments'] = df['missed_payments'].fillna(0)
df['default_flag'] = df['default_flag'].fillna(0)

# Remove negative values if any
num_cols = ['income','loan_amount','disbursed_amount','emi_amount']
for c in num_cols:
    df[c] = df[c].clip(lower=0)

# Create derived metrics
df['emi_to_income_ratio'] = (df['emi_amount'] / df['income']).round(2)

# Income Groups
df['income_group'] = pd.cut(
    df['income'],
    bins=[0,25000,60000,200000],
    labels=['Low Income','Middle Income','High Income']
)

# Credit Score Bands
df['credit_band'] = pd.cut(
    df['credit_score'],
    bins=[0,580,670,750,900],
    labels=['Poor','Fair','Good','Excellent']
)

df.to_csv("clean_credit_risk_dataset.csv", index=False)
print("Saved → clean_credit_risk_dataset.csv")
