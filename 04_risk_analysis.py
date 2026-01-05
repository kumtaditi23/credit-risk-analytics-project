import pandas as pd

df = pd.read_csv("clean_credit_risk_dataset.csv")

# Default rate by income group
print("\nIncome Group vs Default %")
print(
    df.groupby('income_group')['default_flag']
    .mean().mul(100).round(2)
)

# Credit score vs default
print("\nCredit Band vs Default %")
print(
    df.groupby('credit_band')['default_flag']
    .mean().mul(100).round(2)
)

# Employment risk
print("\nEmployment Type vs Default %")
print(
    df.groupby('employment_type')['default_flag']
    .mean().mul(100).round(2)
)

# Loan purpose risk
print("\nLoan Purpose vs Default %")
print(
    df.groupby('loan_purpose')['default_flag']
    .mean().mul(100).round(2)
)

# EMI burden risk bands
df['emi_risk_band'] = pd.cut(
    df['emi_to_income_ratio'],
    bins=[0,0.2,0.4,1],
    labels=['Low Burden','Moderate Burden','High Risk']
)

print("\nEMI Burden vs Default %")
print(
    df.groupby('emi_risk_band')['default_flag']
    .mean().mul(100).round(2)
)
